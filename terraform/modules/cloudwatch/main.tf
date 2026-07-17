resource "aws_cloudwatch_log_group" "airflow" {

  name = "/ecs/${var.project_name}/${var.environment}/airflow"

  retention_in_days = var.retention_days

}