variable "family" {
  type = string
}

variable "image" {
  type = string
}

variable "cpu" {
  type    = number
  default = 1024
}

variable "memory" {
  type    = number
  default = 2048
}

variable "execution_role_arn" {
  type = string
}

variable "task_role_arn" {
  type = string
}

variable "container_name" {
  type    = string
  default = "airflow"
}

variable "region" {
  type = string
}

variable "log_group" {
  type = string
}

variable "command" {
  type = list(string)

  default = []
}

variable "entrypoint" {
  type = list(string)

  default = []
}

variable "environment" {

  type = map(string)

  default = {}

}

variable "secrets" {

  type = list(object({

    name      = string
    valueFrom = string

  }))

  default = []

}

variable "port_mappings" {

  type = list(object({

    containerPort = number
    hostPort      = number
    protocol      = string

  }))

  default = []

}

variable "health_check" {

  type = any

  default = null

}

variable "mount_points" {

  type = any

  default = []

}

variable "volumes" {

  type = any

  default = []

}

variable "readonly_root_filesystem" {

  type = bool

  default = false

}

variable "docker_labels" {

  type = map(string)

  default = {}

}

variable "entry_point" {
  type    = list(string)
  default = null
}
