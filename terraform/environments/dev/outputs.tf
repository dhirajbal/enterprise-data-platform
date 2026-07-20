output "ecs_cluster_name" {
  value = module.ecs_cluster.cluster_name
}

output "webserver_service_name" {
  value = module.webserver_service.service_name
}

output "scheduler_service_name" {
  value = module.scheduler_service.service_name
}

output "ecs_security_group" {
  value = module.security_groups.ecs_security_group_id
}

output "private_subnets" {
  value = module.networking.private_subnet_ids
}

output "public_subnets" {
  value = module.networking.public_subnet_ids
}


output "ecr_repository_url" {
  value = module.ecr.repository_url
}

output "airflow_init_task_definition" {
  value = module.init_task.task_definition_family
}

output "alb_dns_name" {
  value = module.alb.alb_dns_name
}
