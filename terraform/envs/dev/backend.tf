terraform {
  backend "gcs" {
    bucket = "tf-state-ecom-dev" # You create this bucket manually once.
    prefix = "terraform/dev"
  }
}
