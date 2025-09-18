# Deployment Documentation

This document provides guidance for deploying the Flight Informer application.

## Deployment Options

The application can be deployed using:
1. Docker Compose (for development and small-scale production)
2. Kubernetes (for production environments)
3. Cloud platforms (AWS, GCP, Azure)

## Docker Compose Deployment

### Prerequisites
- Docker Engine 20.10+
- Docker Compose 1.29+

### Steps

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd flight-informer
   ```

2. Configure environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with production values
   ```

3. Build and start services:
   ```bash
   docker-compose -f infra/docker/docker-compose.yml up -d
   ```

4. Check service status:
   ```bash
   docker-compose -f infra/docker/docker-compose.yml ps
   ```

5. View logs:
   ```bash
   docker-compose -f infra/docker/docker-compose.yml logs -f
   ```

### Environment Configuration

For production deployment, ensure the following environment variables are properly configured:

- Database credentials
- Redis and RabbitMQ connection strings
- Google OAuth2 credentials
- API keys for external services
- SSL certificates (if not using a reverse proxy)

## Kubernetes Deployment

### Prerequisites
- Kubernetes cluster 1.20+
- kubectl CLI
- Helm 3.0+

### Steps

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd flight-informer
   ```

2. Configure the Helm values:
   ```bash
   cp infra/k8s/helm/flight-informer/values.yaml values.prod.yaml
   # Edit values.prod.yaml with production values
   ```

3. Deploy using Helm:
   ```bash
   helm install flight-informer infra/k8s/helm/flight-informer -f values.prod.yaml
   ```

4. Check deployment status:
   ```bash
   kubectl get pods
   kubectl get services
   ```

### Helm Chart Configuration

The Helm chart supports the following configuration values:

- `replicaCount` - Number of replicas for each service
- `image.repository` - Docker image repository
- `image.tag` - Docker image tag
- `service.type` - Kubernetes service type
- `ingress` - Ingress configuration
- `resources` - CPU and memory resources
- `autoscaling` - Horizontal pod autoscaling configuration

## Database Migration

Database migrations must be applied after deployment:

1. For Docker Compose:
   ```bash
   docker-compose -f infra/docker/docker-compose.yml exec <service-name> alembic upgrade head
   ```

2. For Kubernetes:
   ```bash
   kubectl exec -it <pod-name> -- alembic upgrade head
   ```

## Monitoring and Logging

### Health Checks

Each service exposes a health check endpoint at `/health`.

### Logs

Logs are output to stdout/stderr and can be collected using:
- Docker logging drivers
- Kubernetes logging solutions (Fluentd, Logstash)
- Cloud platform logging services

### Metrics

Services expose metrics in Prometheus format at `/metrics`.

## Backup and Recovery

### Database Backup

Regular backups of PostgreSQL databases should be performed:
- Use `pg_dump` for logical backups
- Use file system snapshots for physical backups
- Store backups in a secure, offsite location

### Recovery Procedure

1. Restore the database from backup
2. Reapply any migrations made after the backup
3. Restart services

## Security Considerations

### Secrets Management

- Use Kubernetes secrets or HashiCorp Vault for managing secrets
- Never store secrets in configuration files or environment variables
- Rotate secrets regularly

### Network Security

- Use network policies to restrict service communication
- Enable TLS encryption for all service communication
- Use a service mesh (Istio, Linkerd) for advanced security features

### Authentication and Authorization

- Ensure all API endpoints are properly protected
- Use rate limiting to prevent abuse
- Implement proper session management

## Scaling

### Horizontal Scaling

- Use Kubernetes Horizontal Pod Autoscaler
- Configure resource requests and limits
- Use Redis clustering for caching
- Use RabbitMQ clustering for messaging

### Vertical Scaling

- Increase resource limits for services
- Use larger instance types for database and message broker

## Troubleshooting

### Common Issues

1. **Services not starting**: Check logs and ensure all dependencies are available
2. **Database connection failures**: Verify connection strings and network connectivity
3. **Authentication issues**: Check OAuth2 configuration and credentials
4. **Performance problems**: Check resource usage and consider scaling

### Useful Commands

- Check pod status: `kubectl get pods`
- Check service status: `kubectl get services`
- View logs: `kubectl logs <pod-name>`
- Describe resources: `kubectl describe <resource-type> <resource-name>`