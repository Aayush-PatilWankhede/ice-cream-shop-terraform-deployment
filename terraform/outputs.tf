output "application_url" {
  description = "URL to access the Ice Cream web application"
  value       = "http://localhost:${var.host_port}"
}

output "container_name" {
  description = "Running Docker container name"
  value       = docker_container.icecream_container.name
}
