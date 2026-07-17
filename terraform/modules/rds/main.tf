resource "aws_db_subnet_group" "this" {

  name = "${var.project_name}-${var.environment}-db-subnets"

  subnet_ids = var.subnet_ids

  tags = {
    Name = "${var.project_name}-${var.environment}-db-subnets"
  }
}

resource "aws_db_instance" "this" {

  identifier = "${var.project_name}-${var.environment}-airflow-db"

  engine = "postgres"

  engine_version = "17"

  instance_class = "db.t4g.micro"

  allocated_storage = 20

  db_name = var.db_name

  username = var.username

  password = var.password

  storage_encrypted = true

  publicly_accessible = false

  skip_final_snapshot = true

  deletion_protection = false

  db_subnet_group_name = aws_db_subnet_group.this.name

  vpc_security_group_ids = var.security_group_ids

  backup_retention_period = 1

  apply_immediately = true

  multi_az = false
}
