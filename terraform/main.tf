terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 4.0"
    }
  }
}

provider "aws" {
 access_key = "mock"
 secret_key = "mock"
 region     = "us-east-1"
 skip_credentials_validation = true
  skip_requesting_account_id = true

  # Configuration options
}

resource "aws_instance" "example" {
  ami           = "ami-0c55b2a92453c2bd4" # Replace with a valid AMI
  instance_type = "t2.micro"

 tags = {
    Name = "PoC-AVEVA-Instance"
  }
}