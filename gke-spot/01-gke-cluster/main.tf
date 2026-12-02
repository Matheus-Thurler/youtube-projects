module "gke_spot" {
  source  = "Matheus-Thurler/gke-spot/google"
  version = "~> 1.2.3"

  project_id   = "matheus-cloud-pessoal"
  cluster_name = "youtube-gke-spot"
  zone         = "us-central1-a"

  node_count   = 1
  machine_type = "e2-medium"
  spot_enabled = true
  disk_size_gb = 30
}


output "cluster_name" {
  value = module.gke_spot.cluster_name
}

output "cluster_endpoint" {
  value     = module.gke_spot.cluster_endpoint
  sensitive = true
}

output "node_pool_name" {
  value = module.gke_spot.node_pool_name
}

output "get_credentials_command" {
  value = module.gke_spot.get_credentials_command
}
