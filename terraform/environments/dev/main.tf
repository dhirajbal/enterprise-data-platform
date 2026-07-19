module "networking" {

  source = "../../modules/networking"

  project_name = var.project_name

  environment = var.environment

  vpc_cidr = "10.0.0.0/16"

  public_subnet_1 = "10.0.1.0/24"

  public_subnet_2 = "10.0.2.0/24"

  private_subnet_1 = "10.0.10.0/24"

  private_subnet_2 = "10.0.20.0/24"

  availability_zone_1 = "ap-south-1a"

  availability_zone_2 = "ap-south-1b"

}

module "security_groups" {

  source = "../../modules/security_groups"

  project_name = var.project_name

  environment = var.environment

  vpc_id = module.networking.vpc_id

}

module "iam" {

  source = "../../modules/iam"

  project_name = var.project_name

  environment = var.environment

}

module "ecr" {

  source = "../../modules/ecr"

  project_name = var.project_name

  environment = var.environment

}

module "cloudwatch" {

  source = "../../modules/cloudwatch"

  project_name = var.project_name

  environment = var.environment

}

module "ecs_cluster" {

  source = "../../modules/ecs_cluster"

  project_name = var.project_name
  environment  = var.environment
}

module "init_task" {

  source = "../../modules/ecs_task_definition"

  family = "airflow-init"

  entry_point = [
    "/bin/bash",
    "-c"
  ]

  command = [
    "/init-airflow.sh"
  ]

  execution_role_arn = module.iam.ecs_execution_role_arn

  task_role_arn = module.iam.ecs_task_role_arn

  image = "${module.ecr.repository_url}:${var.image_tag}"

  log_group = module.cloudwatch.log_group_name

  region = var.aws_region

  environment = local.airflow_environment

  cpu = "512"

  memory = "1024"

  port_mappings = []
}

module "webserver_task" {

  source = "../../modules/ecs_task_definition"

  family = "airflow-webserver"

  command = [
    "airflow",
    "webserver"
  ]

  execution_role_arn = module.iam.ecs_execution_role_arn

  task_role_arn = module.iam.ecs_task_role_arn

  image = "${module.ecr.repository_url}:${var.image_tag}"

  log_group = module.cloudwatch.log_group_name

  region = var.aws_region

  environment = local.airflow_environment

  port_mappings = [
    {
      containerPort = 8080
      hostPort      = 8080
      protocol      = "tcp"
    }
  ]

  health_check = {
    command = [
      "CMD-SHELL",
      "curl -f http://localhost:8080/health || exit 1"
    ]
    interval = 30
    timeout  = 5
    retries  = 3
  }
}

module "scheduler_task" {

  source = "../../modules/ecs_task_definition"

  family = "airflow-scheduler"

  command = [
    "airflow",
    "scheduler"
  ]

  execution_role_arn = module.iam.ecs_execution_role_arn

  task_role_arn = module.iam.ecs_task_role_arn

  image = "${module.ecr.repository_url}:${var.image_tag}"

  log_group = module.cloudwatch.log_group_name

  region = var.aws_region

  environment = local.airflow_environment
}

# module "worker_task" {

#   source = "../../modules/ecs_task_definition"

#   family = "airflow-worker"

#   command = [
#     "airflow",
#     "celery",
#     "worker"
#   ]

#   execution_role_arn = module.iam.ecs_execution_role_arn

#   task_role_arn = module.iam.ecs_task_role_arn

#   image = "${module.ecr.repository_url}:${var.image_tag}"

#   log_group = module.cloudwatch.log_group_name

#   region = var.aws_region

#   environment = local.airflow_environment
# }

# module "triggerer_task" {

#   source = "../../modules/ecs_task_definition"

#   family = "airflow-triggerer"

#   command = [
#     "airflow",
#     "triggerer"
#   ]

#   execution_role_arn = module.iam.ecs_execution_role_arn

#   task_role_arn = module.iam.ecs_task_role_arn

#   image = "${module.ecr.repository_url}:${var.image_tag}"

#   log_group = module.cloudwatch.log_group_name

#   region = var.aws_region

#   environment = local.airflow_environment
# }

module "webserver_service" {

  source = "../../modules/ecs_service"

  name = "airflow-webserver"

  container_port = 8080

  container_name = "airflow"

  cluster_id = module.ecs_cluster.cluster_id

  task_definition_arn = module.webserver_task.task_definition_arn

  subnets = module.networking.public_subnet_ids

  security_groups = [
    module.security_groups.ecs_security_group_id
  ]

  target_group_arn = module.alb.target_group_arn

  desired_count = 1

  depends_on = [
    module.alb
  ]
}

module "scheduler_service" {

  source = "../../modules/ecs_service"

  name = "airflow-scheduler"

  cluster_id = module.ecs_cluster.cluster_id

  task_definition_arn = module.scheduler_task.task_definition_arn

  subnets = module.networking.public_subnet_ids

  security_groups = [
    module.security_groups.ecs_security_group_id
  ]

  desired_count = 1
}

# module "worker_service" {

#   source = "../../modules/ecs_service"

#   name = "airflow-worker"

#   cluster_id = module.ecs_cluster.cluster_id

#   task_definition_arn = module.worker_task.task_definition_arn

#   subnets = module.networking.private_subnet_ids

#   security_groups = [
#     module.security_groups.ecs_security_group_id
#   ]

#   desired_count = 1
# }

# module "triggerer_service" {

#   source = "../../modules/ecs_service"

#   name = "airflow-triggerer"

#   cluster_id = module.ecs_cluster.cluster_id

#   task_definition_arn = module.triggerer_task.task_definition_arn

#   subnets = module.networking.private_subnet_ids

#   security_groups = [
#     module.security_groups.ecs_security_group_id
#   ]

#   desired_count = 1
# }

module "alb" {

  source = "../../modules/alb"

  project_name = var.project_name

  environment = var.environment

  vpc_id = module.networking.vpc_id

  public_subnets = module.networking.public_subnet_ids

  alb_security_group = module.security_groups.alb_security_group

}

module "rds" {

  source = "../../modules/rds"

  project_name = var.project_name

  environment = var.environment

  subnet_ids = module.networking.private_subnet_ids

  security_group_ids = [
    module.security_groups.rds_security_group_id
  ]

  username = var.db_username

  password = var.postgres_password

}
