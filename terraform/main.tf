terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

provider "docker" {}

# Build Docker Image
resource "docker_image" "icecream_image" {
  name = "${var.image_name}:latest"

  build {
    context = ".."
  }
}

# Run Docker Container
resource "docker_container" "icecream_container" {
  name  = var.app_name
  image = docker_image.icecream_image.image_id

  ports {
    internal = var.container_port
    external = var.host_port
  }
}
