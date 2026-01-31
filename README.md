# 🍦 Ice Cream Shop – Terraform Docker Deployment

A **Dockerized Flask web application** deployed locally using **Terraform (Infrastructure as Code)**.  
This project demonstrates how to provision and run a web application on **localhost** using Docker containers managed entirely by Terraform.

---

## 📌 Project Overview

The **Ice Cream Shop Web Application** is a simple Flask-based website that allows users to:

- View featured ice cream flavors  
- Explore available flavors with pricing  
- Learn about the shop  
- Navigate through multiple pages using reusable templates  

### 🎯 Project Objectives
- Docker containerization  
- Terraform-based infrastructure provisioning  
- Local deployment using Infrastructure as Code (IaC)  
- Proper GitHub project structure  

---

## 🛠️ Tech Stack

| Category | Technologies |
|--------|--------------|
| Backend | Python, Flask |
| Frontend | HTML5, CSS3, Jinja2 |
| Containerization | Docker |
| Infrastructure as Code | Terraform |
| Version Control | Git & GitHub |
| Platform | Windows (Docker Desktop) |

---

## 📂 Project Structure

```text
ice-cream-shop-terraform-deployment/
│
├── app.py
├── requirements.txt
├── Dockerfile
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── images/
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── flavors.html
│   ├── about.html
│   └── contact.html
│
├── terraform/
│   ├── main.tf
│   ├── variables.tf
│   └── outputs.tf
│
├── .gitignore
└── README.md
