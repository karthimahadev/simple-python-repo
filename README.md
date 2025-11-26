# simple-python-repo
basics data-structure of python

## 🚀 Learning GitHub Actions + Terraform + Azure

This repository now includes a complete learning setup for Infrastructure as Code (IaC) with Terraform and GitHub Actions!

### What's Included

- **Terraform Configuration** - Azure infrastructure defined as code
- **GitHub Actions Workflows** - Automated deployment pipelines
- **Comprehensive Guide** - Learn without needing an Azure account

### Quick Links

- 📚 [Complete Learning Guide](LEARNING_GUIDE.md) - Start here!
- 🔧 [Terraform Configuration](terraform/) - Infrastructure code
- ⚙️ [GitHub Actions Workflows](.github/workflows/) - Automation pipelines

### What You'll Learn

1. **Terraform Basics**
   - Infrastructure as Code concepts
   - HCL syntax and structure
   - Resource management

2. **GitHub Actions**
   - Workflow automation
   - CI/CD pipelines
   - Triggers and jobs

3. **Azure Integration**
   - Cloud resource deployment
   - Authentication methods
   - Best practices

### Get Started

```bash
# Validate Terraform configuration (no Azure account needed)
cd terraform
terraform init -backend=false
terraform validate
terraform fmt

# Push changes to trigger GitHub Actions workflow
git add .
git commit -m "Learning Terraform and GitHub Actions"
git push
```

### Learning Path

1. ✅ Read [LEARNING_GUIDE.md](LEARNING_GUIDE.md)
2. ✅ Explore Terraform files in `terraform/`
3. ✅ Review GitHub Actions workflows in `.github/workflows/`
4. ✅ Make changes and watch workflows run
5. ✅ (Optional) Deploy to Azure when ready

No Azure account? No problem! You can learn 80% of the concepts without spending a penny.

---

See [LEARNING_GUIDE.md](LEARNING_GUIDE.md) for detailed instructions and explanations.
