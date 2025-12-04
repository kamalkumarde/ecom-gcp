terraform {
  required_version = ">= 1.5.0"

  required_providers {
    google = {
      source  = "hashicorp/google"
      version = ">= 5.0.0"
    }
  }
}

provider "google" {
  project = var.project_id
  region  = var.region
}

module "gcs" {
  source     = "../../modules/gcs"
  project_id = var.project_id
  env        = var.env
}

module "pubsub" {
  source     = "../../modules/pubsub"
  project_id = var.project_id
  env        = var.env
}

module "bigquery" {
  source     = "../../modules/bigquery"
  project_id = var.project_id
  env        = var.env
}

output "raw_bucket_name" {
  value = module.gcs.raw_bucket_name
}

output "orders_topic" {
  value = module.pubsub.orders_topic
}

output "staging_dataset_id" {
  value = module.bigquery.staging_dataset_id
}
