variable "region" {
  description = "AWS region"
  type        = string
  default     = "ap-south-1" # Mumbai. Use me-central-1 for UAE.
}

variable "project" {
  description = "Name prefix for all resources"
  type        = string
  default     = "devops-portfolio"
}

variable "vpc_cidr" {
  description = "CIDR block for the VPC"
  type        = string
  default     = "10.0.0.0/16"
}

variable "public_subnet_cidr" {
  description = "CIDR block for the public subnet"
  type        = string
  default     = "10.0.1.0/24"
}
