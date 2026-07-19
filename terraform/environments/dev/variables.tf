variable "aws_region" {
  type = string
}

variable "project_name" {
  type = string
}

variable "environment" {
  type = string
}

variable "db_username" {
  default = "airflow"
}

variable "postgres_password" {
  type      = string
  sensitive = true
}

variable "fernet_key" {
  type      = string
  sensitive = true
}

variable "webserver_secret_key" {
  type      = string
  sensitive = true
}

# variable "rds_endpoint" {
#   type        = string
#   description = "The RDS PostgreSQL instance endpoint"
# }

# variable "redis_endpoint" {
#   type        = string
#   description = "The Redis instance endpoint"
# }

variable "image_tag" {

  default = "latest"

}

variable "airflow_admin_password" {
  type      = string
  sensitive = true
}
