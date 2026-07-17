output "alb_dns_name" {

  value = aws_lb.this.dns_name

}

output "target_group_arn" {

  value = aws_lb_target_group.airflow.arn

}

output "listener_arn" {

  value = aws_lb_listener.http.arn

}