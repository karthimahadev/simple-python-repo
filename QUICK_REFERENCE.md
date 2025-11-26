# Quick Reference Guide

## Terraform Commands

### Essential Commands
```bash
# Initialize Terraform (downloads providers)
terraform init

# Initialize without remote backend (for learning)
terraform init -backend=false

# Validate configuration syntax
terraform validate

# Format code
terraform fmt

# Format and show what changed
terraform fmt -diff

# Check formatting without changes
terraform fmt -check

# Create execution plan
terraform plan

# Create plan and save to file
terraform plan -out=tfplan

# Apply changes (with confirmation)
terraform apply

# Apply saved plan
terraform apply tfplan

# Apply without confirmation (dangerous!)
terraform apply -auto-approve

# Destroy all resources
terraform destroy

# Show current state
terraform show

# List resources in state
terraform state list

# View outputs
terraform output

# View specific output
terraform output app_service_url

# View outputs as JSON
terraform output -json
```

### Working Directory Commands
```bash
# Navigate to terraform directory
cd terraform

# Go back to root
cd ..
```

## GitHub Actions

### Viewing Workflows
```bash
# Open repository in browser
# Navigate to: Actions tab

# Or use GitHub CLI
gh workflow list
gh workflow view
gh run list
gh run view
```

### Triggering Workflows

1. **Automatic (Push)**
   ```bash
   git add .
   git commit -m "Update infrastructure"
   git push
   ```

2. **Manual Trigger**
   - Go to Actions tab
   - Select workflow
   - Click "Run workflow"
   - Choose branch and options

3. **Via GitHub CLI**
   ```bash
   gh workflow run terraform-azure.yml
   ```

## Git Commands

### Basic Workflow
```bash
# Check status
git status

# Add files
git add .
git add terraform/main.tf

# Commit changes
git commit -m "Your message"

# Push to GitHub
git push

# Push new branch
git push -u origin branch-name

# Pull latest changes
git pull

# View commit history
git log --oneline
```

### Branching
```bash
# Create new branch
git checkout -b feature/my-feature

# Switch branches
git checkout main

# List branches
git branch

# Delete branch
git branch -d feature/my-feature
```

## Azure CLI (When You Have Azure Account)

### Authentication
```bash
# Login
az login

# Show current account
az account show

# List subscriptions
az account list --output table

# Set subscription
az account set --subscription "subscription-id"
```

### Resource Management
```bash
# List resource groups
az group list --output table

# Show resource group
az group show --name python-app-rg

# List all resources in resource group
az resource list --resource-group python-app-rg --output table

# Delete resource group (careful!)
az group delete --name python-app-rg
```

### App Service
```bash
# List web apps
az webapp list --output table

# Show web app
az webapp show --name app-name --resource-group rg-name

# View logs
az webapp log tail --name app-name --resource-group rg-name

# Restart app
az webapp restart --name app-name --resource-group rg-name
```

## File Structure Navigation

```bash
# List files
ls -la

# View file contents
cat terraform/main.tf

# View with line numbers
cat -n terraform/main.tf

# View first 20 lines
head -n 20 LEARNING_GUIDE.md

# View last 20 lines
tail -n 20 LEARNING_GUIDE.md

# Search for text
grep "resource" terraform/main.tf

# Find files
find . -name "*.tf"
```

## Terraform Variable Files

### Using Variables

1. **Default values** (in variables.tf)
   ```hcl
   variable "location" {
     default = "East US"
   }
   ```

2. **terraform.tfvars file**
   ```bash
   cp terraform.tfvars.example terraform.tfvars
   # Edit terraform.tfvars
   ```

3. **Command line**
   ```bash
   terraform plan -var="location=West US"
   ```

4. **Environment variables**
   ```bash
   export TF_VAR_location="West US"
   terraform plan
   ```

## Common Workflows

### Workflow 1: Make Infrastructure Changes
```bash
# 1. Create new branch
git checkout -b feature/add-database

# 2. Edit Terraform files
# (make your changes)

# 3. Validate changes
cd terraform
terraform init -backend=false
terraform validate
terraform fmt

# 4. Commit and push
git add .
git commit -m "Add database resource"
git push -u origin feature/add-database

# 5. Create pull request
# GitHub Actions will run terraform plan

# 6. Review plan in PR comments

# 7. Merge PR
# GitHub Actions will run terraform apply
```

### Workflow 2: Local Testing
```bash
# 1. Make changes to Terraform files

# 2. Format code
terraform fmt

# 3. Validate
terraform validate

# 4. Review plan (if you have Azure)
terraform plan

# 5. Commit when satisfied
git add .
git commit -m "Update configuration"
```

### Workflow 3: Destroy Resources
```bash
# Option 1: Terraform command (if local)
terraform destroy

# Option 2: GitHub Actions manual trigger
# - Go to Actions tab
# - Select "Terraform Azure Deployment"
# - Run workflow
# - Select "destroy" action
```

## Debugging

### Terraform Debugging
```bash
# Enable detailed logs
export TF_LOG=DEBUG
terraform plan

# Specific log level
export TF_LOG=TRACE
export TF_LOG=DEBUG
export TF_LOG=INFO
export TF_LOG=WARN
export TF_LOG=ERROR

# Disable logging
unset TF_LOG

# Save logs to file
export TF_LOG_PATH=terraform.log
terraform apply
```

### GitHub Actions Debugging
```yaml
# Add to workflow step
- name: Debug
  run: |
    echo "Current directory: $(pwd)"
    echo "Files: $(ls -la)"
    env
```

## Environment Variables

### Terraform with Azure
```bash
# Using environment variables for auth
export ARM_CLIENT_ID="00000000-0000-0000-0000-000000000000"
export ARM_CLIENT_SECRET="your-secret"
export ARM_SUBSCRIPTION_ID="00000000-0000-0000-0000-000000000000"
export ARM_TENANT_ID="00000000-0000-0000-0000-000000000000"

terraform plan
```

### GitHub Actions Secrets
```bash
# Set via GitHub UI:
# Settings → Secrets and variables → Actions → New repository secret

# Or via GitHub CLI:
gh secret set AZURE_CLIENT_ID
gh secret set AZURE_SUBSCRIPTION_ID
gh secret set AZURE_TENANT_ID
```

## Useful Terraform State Commands

```bash
# Show state
terraform show

# List all resources
terraform state list

# Show specific resource
terraform state show azurerm_resource_group.main

# Remove resource from state (doesn't delete in Azure)
terraform state rm azurerm_resource_group.main

# Import existing Azure resource
terraform import azurerm_resource_group.main /subscriptions/xxx/resourceGroups/my-rg

# Move resource in state
terraform state mv azurerm_resource_group.main azurerm_resource_group.new

# Pull remote state
terraform state pull

# Push local state
terraform state push
```

## Keyboard Shortcuts (GitHub Web)

| Action | Shortcut |
|--------|----------|
| Search | `/` or `s` |
| Go to Actions | `g` + `a` |
| Go to Pull Requests | `g` + `p` |
| Go to Issues | `g` + `i` |
| Go to Code | `g` + `c` |
| Create new file | `c` |

## Tips

### Terraform Tips
- Always run `terraform plan` before `apply`
- Use `terraform fmt` before committing
- Keep state files secure and backed up
- Use remote state for team collaboration
- Tag resources for organization
- Use modules for reusable components

### GitHub Actions Tips
- Test workflows on feature branches
- Use `workflow_dispatch` for manual testing
- Cache dependencies to speed up workflows
- Use environments for approval gates
- Keep secrets in GitHub Secrets
- Use matrix strategy for multiple environments

### General Tips
- Commit often with clear messages
- Use pull requests for code review
- Keep infrastructure code in version control
- Document your changes
- Test in dev before prod
- Monitor costs in Azure

## Troubleshooting Quick Fixes

| Problem | Solution |
|---------|----------|
| Terraform not found | Install Terraform or use GitHub Actions |
| Backend error | Use `terraform init -backend=false` |
| Auth failed | Check `az login` or environment variables |
| State locked | Wait or force-unlock (careful!) |
| Resource exists | Import or use different name |
| Validation failed | Check syntax in `.tf` files |
| Plan failed | Check Azure permissions and quotas |

## Learning Resources URLs

- Terraform Docs: https://www.terraform.io/docs
- Azure Provider: https://registry.terraform.io/providers/hashicorp/azurerm/latest/docs
- GitHub Actions: https://docs.github.com/en/actions
- Azure Free Account: https://azure.microsoft.com/free/
- Terraform Learn: https://learn.hashicorp.com/terraform

---

For detailed explanations, see [LEARNING_GUIDE.md](LEARNING_GUIDE.md)
