# Terraform Configuration for Azure

This directory contains Terraform configuration files to deploy a Python web application to Azure.

## Quick Start

### Prerequisites
- Terraform >= 1.0
- Azure CLI (for local development)
- Azure subscription (for actual deployment)

### Learning Mode (No Azure Account Required)

```bash
# Navigate to terraform directory
cd terraform

# Initialize Terraform (without backend)
terraform init -backend=false

# Validate configuration
terraform validate

# Check formatting
terraform fmt -check

# Format files
terraform fmt
```

### With Azure Account

```bash
# Login to Azure
az login

# Initialize Terraform
terraform init

# Create execution plan
terraform plan

# Apply changes
terraform apply

# View outputs
terraform output

# Destroy resources (when done)
terraform destroy
```

## Files Overview

| File | Purpose |
|------|---------|
| `providers.tf` | Azure provider configuration and Terraform settings |
| `variables.tf` | Input variable definitions with defaults and validation |
| `main.tf` | Main infrastructure resources (resource group, app service, storage) |
| `outputs.tf` | Output values displayed after deployment |
| `terraform.tfvars.example` | Example variable values (copy to `terraform.tfvars`) |

## Resources Created

This configuration creates:

1. **Resource Group** - Container for all resources
2. **App Service Plan** - Compute resources for web apps (Linux, B1 SKU)
3. **Linux Web App** - Python 3.11 web application
4. **Storage Account** - Standard LRS storage
5. **Storage Container** - Private blob container for app data

## Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `resource_group_name` | Name of the resource group | `python-app-rg` |
| `location` | Azure region | `East US` |
| `environment` | Environment (dev/staging/prod) | `dev` |
| `app_name` | Application name | `simple-python-app` |
| `app_service_sku` | App Service Plan SKU | `B1` |
| `tags` | Resource tags | See variables.tf |

## Customization

1. Copy example variables file:
   ```bash
   cp terraform.tfvars.example terraform.tfvars
   ```

2. Edit `terraform.tfvars` with your values:
   ```hcl
   resource_group_name = "my-app-rg"
   location            = "West US"
   environment         = "prod"
   app_name            = "my-python-app"
   ```

3. Run terraform:
   ```bash
   terraform plan
   terraform apply
   ```

## Outputs

After deployment, you'll see:
- Resource group name and location
- App Service name and URL
- Storage account details

## Cost Estimate

Approximate monthly costs (East US, as of 2024):
- App Service Plan (B1): ~$13/month
- Storage Account (Standard LRS): ~$0.02/GB/month

**Note**: Always run `terraform destroy` when done testing to avoid charges.

## Learning Resources

See the main [LEARNING_GUIDE.md](../LEARNING_GUIDE.md) for detailed explanations of:
- How Terraform works
- Understanding each file
- GitHub Actions integration
- Best practices
- Learning without Azure account

## Terraform State

**Important**:
- Never commit `terraform.tfstate` files
- For production, use remote state (Azure Storage, Terraform Cloud)
- Enable state locking to prevent conflicts

## Security

- Never commit secrets or credentials
- Use environment variables or Azure CLI authentication
- In GitHub Actions, use secrets for sensitive values
- Follow least-privilege principle for Azure permissions

## Next Steps

1. **Learn**: Read [LEARNING_GUIDE.md](../LEARNING_GUIDE.md)
2. **Validate**: Run `terraform validate`
3. **Experiment**: Modify variables and resources
4. **Deploy**: Get Azure account and run `terraform apply`
5. **Automate**: Use GitHub Actions workflows

## Troubleshooting

### "Error: Backend initialization required"
Use `terraform init -backend=false` for learning without Azure.

### "Error: building account"
Ensure you're logged in with `az login` or have proper environment variables set.

### "Error: A resource with the ID already exists"
Either import the existing resource or use a different name.

## Support

For questions or issues:
1. Check [LEARNING_GUIDE.md](../LEARNING_GUIDE.md)
2. Review [Terraform Azure Provider Docs](https://registry.terraform.io/providers/hashicorp/azurerm/latest/docs)
3. Check [Terraform Documentation](https://www.terraform.io/docs)
