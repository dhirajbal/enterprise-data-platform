terraform {
  backend "s3" {
    bucket       = "terraform-state-enterprise-data-platform"
    key          = "prod/terraform.tfstate"
    region       = "ap-south-1"
    use_lockfile = true
    encrypt      = true
  }
}
