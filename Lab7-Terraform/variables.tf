variable "aws_region" {
  description = "AWS region"
  type        = string
  default     = "eu-north-1"
}

variable "ami_id" {
  description = "Ubuntu 24.04 AMI"
  type        = string
  default     = "ami-0c493332ee719c860"
}

variable "instance_type" {
  description = "EC2 instance type"
  type        = string
  default     = "t3.micro"
}

variable "key_name" {
  description = "AWS SSH key pair"
  type        = string
  default     = "lab7-key"
}

variable "ssh_cidr" {
  description = "Allowed SSH source IP"
  type        = string
}

