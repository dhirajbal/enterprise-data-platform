variable "project_name" {
  type = string
}

variable "environment" {
  type = string
}

variable "subnet_ids" {
  type = list(string)
}

variable "security_group_ids" {
  type = list(string)
}

variable "db_name" {
  type    = string
  default = "airflow"
}

variable "username" {
  type = string
}

variable "password" {
  type      = string
  sensitive = true
}
