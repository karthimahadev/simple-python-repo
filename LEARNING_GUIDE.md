# Learning GitHub Actions + Terraform + Azure

This guide will teach you how to use GitHub Actions to automate Terraform deployments to Azure, even without an Azure account.

## Table of Contents
1. [What is Each Technology?](#what-is-each-technology)
2. [Project Structure](#project-structure)
3. [Understanding Terraform Files](#understanding-terraform-files)
4. [Understanding GitHub Actions](#understanding-github-actions)
5. [How They Work Together](#how-they-work-together)
6. [Learning Without Azure Account](#learning-without-azure-account)
7. [Next Steps](#next-steps)

---

## What is Each Technology?

### Terraform
- **What**: Infrastructure as Code (IaC) tool
- **Purpose**: Define cloud resources using code instead of clicking in web consoles
- **Benefits**: Version control, reproducibility, automation
- **Language**: HCL (HashiCorp Configuration Language)

### GitHub Actions
- **What**: CI/CD automation platform built into GitHub
- **Purpose**: Automate workflows like testing, building, deploying
- **Triggers**: Code pushes, pull requests, schedules, manual triggers
- **Runs**: On GitHub-hosted or self-hosted runners

### Azure
- **What**: Microsoft's cloud computing platform
- **Services**: Virtual machines, storage, databases, web apps, etc.
- **Alternative**: You can use the same concepts with AWS, GCP, etc.

---

## Project Structure

```
simple-python-repo/
├── .github/
│   └── workflows/
│       ├── terraform-azure.yml          # Full production workflow
│       └── terraform-plan-only.yml      # Learning workflow (no Azure needed)
├── terraform/
│   ├── providers.tf                     # Azure provider configuration
│   ├── variables.tf                     # Input variable definitions
│   ├── main.tf                          # Main infrastructure resources
│   ├── outputs.tf                       # Output values after deployment
│   └── terraform.tfvars.example         # Example variable values
└── LEARNING_GUIDE.md                    # This file
```

---

## Understanding Terraform Files

### 1. `providers.tf` - Provider Configuration

```hcl
terraform {
  required_version = ">= 1.0"
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~> 3.0"
    }
  }
}

provider "azurerm" {
  features {}
}
```

**What it does:**
- Specifies Terraform version requirements
- Declares the Azure provider (azurerm)
- Configures how Terraform connects to Azure

### 2. `variables.tf` - Input Variables

```hcl
variable "resource_group_name" {
  description = "Name of the Azure Resource Group"
  type        = string
  default     = "python-app-rg"
}
```

**What it does:**
- Defines input parameters for your infrastructure
- Allows customization without changing main code
- Supports validation, defaults, and types

### 3. `main.tf` - Resource Definitions

```hcl
resource "azurerm_resource_group" "main" {
  name     = var.resource_group_name
  location = var.location
}

resource "azurerm_linux_web_app" "main" {
  name                = "${var.app_name}-${var.environment}"
  resource_group_name = azurerm_resource_group.main.name
  # ... more configuration
}
```

**What it does:**
- Defines actual Azure resources to create
- Resource Group: Container for resources
- App Service Plan: Compute resources for web apps
- Web App: Hosts your Python application
- Storage Account: Stores data and files

### 4. `outputs.tf` - Output Values

```hcl
output "app_service_url" {
  description = "URL of the deployed application"
  value       = "https://${azurerm_linux_web_app.main.default_hostname}"
}
```

**What it does:**
- Displays important information after deployment
- Useful for getting URLs, IPs, connection strings
- Can be used by other Terraform modules or scripts

---

## Understanding GitHub Actions

### Workflow File Structure

```yaml
name: 'Terraform Azure Deployment'

on:
  push:
    branches: [main]

jobs:
  terraform:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout Code
        uses: actions/checkout@v4

      - name: Setup Terraform
        uses: hashicorp/setup-terraform@v3

      - name: Terraform Init
        run: terraform init
```

### Key Concepts

#### 1. **Triggers (`on:`)**
```yaml
on:
  push:              # When code is pushed
  pull_request:      # When PR is opened
  workflow_dispatch: # Manual trigger
```

#### 2. **Jobs**
- A workflow contains one or more jobs
- Jobs run in parallel by default
- Can depend on other jobs

#### 3. **Steps**
- Sequential tasks within a job
- Can run commands or use actions
- Share the same runner environment

#### 4. **Actions**
Pre-built reusable components:
- `actions/checkout@v4` - Downloads your code
- `hashicorp/setup-terraform@v3` - Installs Terraform
- `azure/login@v1` - Authenticates with Azure

#### 5. **Environment Variables**
```yaml
env:
  TF_VERSION: '1.6.0'
  ARM_CLIENT_ID: ${{ secrets.AZURE_CLIENT_ID }}
```

#### 6. **Secrets**
Encrypted values stored in GitHub:
- `AZURE_CLIENT_ID`
- `AZURE_SUBSCRIPTION_ID`
- `AZURE_TENANT_ID`

---

## How They Work Together

### The Complete Flow

```
1. Developer pushes code to GitHub
         ↓
2. GitHub Actions workflow triggers
         ↓
3. Checkout code from repository
         ↓
4. Setup Terraform on runner
         ↓
5. Authenticate with Azure
         ↓
6. Terraform Init (download providers)
         ↓
7. Terraform Validate (check syntax)
         ↓
8. Terraform Plan (preview changes)
         ↓
9. [On PR] Post plan to PR comments
         ↓
10. [On main branch] Terraform Apply
         ↓
11. Azure resources created/updated
         ↓
12. Output deployment information
```

### Workflow Stages Explained

#### Stage 1: Format & Validate
```bash
terraform fmt -check   # Ensures consistent formatting
terraform validate     # Checks configuration syntax
```

#### Stage 2: Initialize
```bash
terraform init         # Downloads providers, sets up backend
```

#### Stage 3: Plan
```bash
terraform plan         # Shows what will change
```
- Creates execution plan
- Shows resources to add/change/destroy
- Doesn't make any actual changes
- Safe to run anytime

#### Stage 4: Apply
```bash
terraform apply        # Actually creates/updates resources
```
- Executes the plan
- Creates real Azure resources
- **Costs money** - only runs on main branch
- Can be auto-approved in CI/CD

#### Stage 5: Destroy (optional)
```bash
terraform destroy      # Deletes all managed resources
```
- Removes all infrastructure
- Useful for cleaning up dev environments

---

## Learning Without Azure Account

You can learn 80% of the concepts without spending money or having an Azure account!

### What You Can Do Now

#### 1. **Validate Terraform Syntax**
```bash
cd terraform
terraform init -backend=false
terraform validate
```

#### 2. **Check Formatting**
```bash
terraform fmt -check
terraform fmt  # Auto-format files
```

#### 3. **Review Configuration**
- Read the `.tf` files
- Understand resource relationships
- Modify variables and see how they're used

#### 4. **Run the Learning Workflow**
The `terraform-plan-only.yml` workflow runs without Azure credentials:
- Push to any branch
- Watch Actions tab in GitHub
- See validation and formatting checks

#### 5. **Simulate Plan (if you install Terraform locally)**
```bash
# This will fail at plan stage but you'll learn the process
terraform init
terraform plan
```

### What You'll Need Azure For

To actually run `terraform plan` and `terraform apply`:
1. Azure account (free tier available)
2. Service Principal or Managed Identity
3. GitHub secrets configured

---

## Terraform Commands Cheat Sheet

```bash
# Initialize working directory
terraform init

# Validate configuration
terraform validate

# Format code
terraform fmt

# Create execution plan
terraform plan

# Show current state
terraform show

# Apply changes
terraform apply

# Destroy infrastructure
terraform destroy

# List all resources in state
terraform state list

# Show specific resource
terraform state show azurerm_resource_group.main

# View outputs
terraform output
```

---

## GitHub Actions Workflow Breakdown

### Our Two Workflows

#### 1. `terraform-plan-only.yml` (Learning)
**Purpose**: Safe to run without Azure
**Runs**: On every push
**Steps**:
- ✅ Format check
- ✅ Init (no backend)
- ✅ Validate

**Learn**: Basic Terraform and GitHub Actions concepts

#### 2. `terraform-azure.yml` (Production)
**Purpose**: Full deployment pipeline
**Runs**: On main branch push, PRs, manual trigger
**Steps**:
- ✅ All validation steps
- ✅ Azure authentication
- ✅ Terraform plan
- ✅ PR comments
- ✅ Auto-apply on main
- ✅ Manual destroy option

**Learn**: Complete CI/CD pipeline

---

## Authentication Methods

### Method 1: OIDC (OpenID Connect) - Recommended
```yaml
- uses: azure/login@v1
  with:
    client-id: ${{ secrets.AZURE_CLIENT_ID }}
    tenant-id: ${{ secrets.AZURE_TENANT_ID }}
    subscription-id: ${{ secrets.AZURE_SUBSCRIPTION_ID }}
```
**Benefits**:
- No passwords or keys stored
- More secure
- Automatic token rotation

### Method 2: Service Principal (Traditional)
```yaml
- uses: azure/login@v1
  with:
    creds: ${{ secrets.AZURE_CREDENTIALS }}
```
**Benefits**:
- Simpler setup
- Works everywhere

---

## Best Practices

### 1. **State Management**
- Store Terraform state remotely (Azure Storage, Terraform Cloud)
- Never commit `terraform.tfstate` to git
- Enable state locking to prevent concurrent modifications

### 2. **Security**
- Never commit secrets or credentials
- Use GitHub secrets for sensitive values
- Prefer OIDC over service principals
- Restrict Azure permissions to minimum needed

### 3. **Code Organization**
- Separate environments (dev, staging, prod)
- Use modules for reusable components
- Keep files focused and organized

### 4. **CI/CD Pipeline**
- Always run plan on PRs
- Require approval for production
- Use environments for approval gates
- Test in dev before prod

### 5. **Documentation**
- Comment complex resources
- Document variables clearly
- Keep README updated
- Document required secrets

---

## Common Workflow Patterns

### Pattern 1: Plan on PR, Apply on Merge
```yaml
on:
  pull_request:
    # Run plan and comment on PR
  push:
    branches: [main]
    # Run apply only when merged to main
```

### Pattern 2: Manual Approval
```yaml
environment:
  name: production
  # Configure environment protection rules in GitHub
```

### Pattern 3: Multiple Environments
```yaml
strategy:
  matrix:
    environment: [dev, staging, prod]
```

---

## Troubleshooting Guide

### Issue: "Terraform not installed"
**Solution**: Use `hashicorp/setup-terraform` action

### Issue: "Backend initialization failed"
**Solution**: Use `terraform init -backend=false` for learning

### Issue: "Authentication failed"
**Solution**: Check GitHub secrets are configured correctly

### Issue: "Resource already exists"
**Solution**: Import existing resources or use different names

---

## Next Steps

### Level 1: Beginner (No Azure Account)
- ✅ Read all Terraform files
- ✅ Understand resource relationships
- ✅ Run validation workflow
- ✅ Modify variables and see impact
- ✅ Learn HCL syntax

### Level 2: Intermediate (Free Azure Account)
- Create Azure free account
- Set up service principal
- Configure GitHub secrets
- Run full workflow
- Deploy real resources
- Experiment with changes

### Level 3: Advanced
- Add Terraform backend
- Implement state locking
- Create reusable modules
- Add multiple environments
- Implement approval gates
- Add automated testing
- Monitor costs

---

## Additional Resources

### Terraform
- [Terraform Documentation](https://www.terraform.io/docs)
- [Azure Provider Docs](https://registry.terraform.io/providers/hashicorp/azurerm/latest/docs)
- [Learn Terraform](https://learn.hashicorp.com/terraform)

### GitHub Actions
- [GitHub Actions Docs](https://docs.github.com/en/actions)
- [Workflow Syntax](https://docs.github.com/en/actions/reference/workflow-syntax-for-github-actions)
- [Actions Marketplace](https://github.com/marketplace?type=actions)

### Azure
- [Azure Free Account](https://azure.microsoft.com/free/)
- [Azure Documentation](https://docs.microsoft.com/azure/)
- [Service Principal Setup](https://docs.microsoft.com/en-us/azure/developer/github/connect-from-azure)

---

## Practice Exercises

### Exercise 1: Read and Understand
1. Open `terraform/main.tf`
2. Identify each resource type
3. Understand the dependencies between resources
4. Trace how variables are used

### Exercise 2: Modify Configuration
1. Change the default location in `variables.tf`
2. Add a new tag in the tags variable
3. Run validation workflow
4. See if configuration is still valid

### Exercise 3: Workflow Exploration
1. Push a change to trigger workflow
2. Watch workflow run in Actions tab
3. Read workflow logs
4. Understand each step's purpose

### Exercise 4: Plan Your Own Infrastructure
1. Research Azure resources you'd like to create
2. Write Terraform configuration for them
3. Validate syntax
4. Share with others for review

---

## Summary

**What You've Learned:**
- ✅ Infrastructure as Code with Terraform
- ✅ Terraform file structure and syntax
- ✅ GitHub Actions workflow automation
- ✅ CI/CD pipeline for infrastructure
- ✅ Azure resource management
- ✅ Security best practices

**What You Can Do:**
- ✅ Write Terraform configurations
- ✅ Create GitHub Actions workflows
- ✅ Understand the deployment pipeline
- ✅ Validate infrastructure code
- ✅ Ready to deploy when you get Azure access

**The Power of This Approach:**
- Infrastructure is version controlled
- Changes are reviewed via pull requests
- Deployments are automated and consistent
- Infrastructure is documented in code
- Easy to replicate across environments

---

Happy Learning! 🚀
