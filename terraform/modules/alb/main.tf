resource "aws_lb" "this" {

  name = "${var.project_name}-${var.environment}"

  load_balancer_type = "application"

  internal = false

  security_groups = [
    var.alb_security_group
  ]

  subnets = var.public_subnets

  enable_deletion_protection = false
}


resource "aws_lb_target_group" "airflow" {

  name = "${var.project_name}-tg"

  port = 8080

  protocol = "HTTP"

  target_type = "ip"

  vpc_id = var.vpc_id

  health_check {

    path = "/health"

    interval = 30

    timeout = 5

    healthy_threshold = 2

    unhealthy_threshold = 2
  }

}


resource "aws_lb_listener" "http" {

  load_balancer_arn = aws_lb.this.arn

  port = 80

  protocol = "HTTP"

  default_action {

    type = "forward"

    target_group_arn = aws_lb_target_group.airflow.arn

  }

}