output "instance_id" {
  description = "EC2 instance ID"
  value       = aws_instance.lab7_vm.id
}

output "public_ip" {
  description = "Public IP address"
  value       = aws_instance.lab7_vm.public_ip
}

output "website_url" {
  description = "Nginx website URL"
  value       = "http://${aws_instance.lab7_vm.public_ip}"
}

