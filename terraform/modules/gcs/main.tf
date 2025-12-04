resource "google_storage_bucket" "raw" {
  name          = "${var.project_id}-${var.env}-raw"
  location      = var.location
  project       = var.project_id
  force_destroy = true

  uniform_bucket_level_access = true
}
