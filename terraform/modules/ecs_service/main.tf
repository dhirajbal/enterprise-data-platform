resource "aws_ecs_service" "this" {

  name            = var.name
  cluster         = var.cluster_id
  task_definition = var.task_definition_arn

  desired_count = var.desired_count

  launch_type = var.launch_type

  enable_execute_command = var.enable_execute_command

  deployment_minimum_healthy_percent = 100

  deployment_maximum_percent = 200


  network_configuration {

    subnets = var.subnets

    security_groups = var.security_groups

    assign_public_ip = var.assign_public_ip

  }

  dynamic "load_balancer" {

    for_each = var.target_group_arn == null ? [] : [1]

    content {

      target_group_arn = var.target_group_arn

      container_name = var.container_name

      container_port = var.container_port

    }
  }

}
