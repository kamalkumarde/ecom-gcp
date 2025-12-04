resource "google_pubsub_topic" "orders" {
  name    = "orders-topic-${var.env}"
  project = var.project_id
}

resource "google_pubsub_topic" "events" {
  name    = "events-topic-${var.env}"
  project = var.project_id
}

resource "google_pubsub_subscription" "orders_sub" {
  name  = "orders-sub-${var.env}"
  topic = google_pubsub_topic.orders.id
}

resource "google_pubsub_subscription" "events_sub" {
  name  = "events-sub-${var.env}"
  topic = google_pubsub_topic.events.id
}
