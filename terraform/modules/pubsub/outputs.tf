output "orders_topic" {
  value = google_pubsub_topic.orders.name
}

output "events_topic" {
  value = google_pubsub_topic.events.name
}

output "orders_subscription" {
  value = google_pubsub_subscription.orders_sub.name
}

output "events_subscription" {
  value = google_pubsub_subscription.events_sub.name
}
