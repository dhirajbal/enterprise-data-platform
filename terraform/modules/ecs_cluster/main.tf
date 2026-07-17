resource "aws_ecs_cluster" "airflow" {

  name = "${var.project_name}-${var.environment}"

  setting {

    name  = "containerInsights"

    value = "enabled"

  }
  configuration {
    execute_command_configuration {
      logging = "DEFAULT"
    }
  }

  tags = {
    Name = "${var.project_name}-${var.environment}"
  }

}