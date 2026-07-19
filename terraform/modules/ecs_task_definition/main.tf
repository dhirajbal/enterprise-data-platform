resource "aws_ecs_task_definition" "this" {

  family = var.family

  network_mode = "awsvpc"

  requires_compatibilities = ["FARGATE"]

  cpu = var.cpu

  memory = var.memory

  execution_role_arn = var.execution_role_arn

  task_role_arn = var.task_role_arn

  runtime_platform {

    operating_system_family = "LINUX"

    cpu_architecture = "X86_64"

  }

  container_definitions = jsonencode([
    merge(
      {
        name      = var.container_name
        image     = var.image
        essential = true
        command   = var.command
        environment = [
          for key, value in var.environment : {
            name  = key
            value = value
          }
        ]
        portMappings = [
          {
            containerPort = 8080
            hostPort      = 8080
            protocol      = "tcp"
          }
        ]
        logConfiguration = {
          logDriver = "awslogs"
          options = {
            awslogs-group         = var.log_group
            awslogs-region        = var.region
            awslogs-stream-prefix = "ecs"
          }
        }
      },
      var.entry_point != null ? {
        entryPoint = var.entry_point
      } : {},
      length(var.port_mappings) > 0 ? { portMappings = var.port_mappings } : {},
      var.health_check != null ? { healthCheck = var.health_check } : {}
    )
  ])

}
