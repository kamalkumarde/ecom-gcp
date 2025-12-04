resource "google_bigquery_dataset" "staging" {
  dataset_id                 = "staging_${var.env}"
  project                    = var.project_id
  location                   = var.location
  delete_contents_on_destroy = true
}
