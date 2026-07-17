output "cluster_id" {
  value = aws_ecs_cluster.airflow.id
}

output "cluster_name" {
  value = aws_ecs_cluster.airflow.name
}

output "cluster_arn" {
  value = aws_ecs_cluster.airflow.arn
}