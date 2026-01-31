variable "app_name" {
  description = "Name of the Docker container"
  type        = string
  default     = "icecream_app"
}

variable "image_name" {
  description = "Docker image name for the Flask application"
  type        = string
  default     = "ice-cream-shop"
}

variable "container_port" {
  description = "Port on which Flask app runs inside container"
  type        = number
  default     = 5000
}

variable "host_port" {
  description = "Port exposed on localhost"
  type        = number
  default     = 5000
}
