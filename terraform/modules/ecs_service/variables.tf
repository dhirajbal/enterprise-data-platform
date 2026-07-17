variable "name" {
  type = string
}

variable "cluster_id" {
  type = string
}

variable "task_definition_arn" {
  type = string
}

variable "desired_count" {
  type    = number
  default = 1
}

variable "subnets" {
  type = list(string)
}

variable "security_groups" {
  type = list(string)
}

variable "assign_public_ip" {
  type    = bool
  default = true
}

variable "launch_type" {
  type    = string
  default = "FARGATE"
}

variable "enable_execute_command" {
  type    = bool
  default = true
}

variable "target_group_arn" {
  type    = string
  default = null
}

variable "container_name" {
  type    = string
  default = null
}

variable "container_port" {
  type    = number
  default = null
}
