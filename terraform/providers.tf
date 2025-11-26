# Configure the Azure Provider
terraform {
  required_version = ">= 1.0"

  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~> 3.0"
    }
  }

  # Backend configuration for storing Terraform state
  # Uncomment when you have an Azure Storage Account
  # backend "azurerm" {
  #   resource_group_name  = "terraform-state-rg"
  #   storage_account_name = "tfstateaccount"
  #   container_name       = "tfstate"
  #   key                  = "terraform.tfstate"
  # }
}

provider "azurerm" {
  features {}

  # Authentication will be handled via:
  # - Azure CLI (local development)
  # - Service Principal (GitHub Actions)
  # - Managed Identity (when running in Azure)
}
