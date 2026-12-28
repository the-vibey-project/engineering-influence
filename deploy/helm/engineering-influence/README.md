# engineering-influence Helm chart

This chart runs the API and the worker on Kubernetes, plus the optional services they use. You choose whether each
service comes from the chart or from outside it, and every choice is one value.

The defaults deploy nothing extra. They expect a Secret you create, named in `existingSecret`, that holds the app's
settings. If you add a key of your own to it, such as a model key or a search key, list it in `extraSecretKeys`, or it
never reaches a pod. The full install is in `docs/DEPLOYMENT.md`.

## Turn on a service from the chart

| Need | Value | What it deploys |
|---|---|---|
| Database | `postgres.enabled` | A single Postgres |
| Queue | `rabbitmq.enabled` | RabbitMQ |
| Secrets, on a local cluster only | `openbao.enabled` with `devMode: true` | A single in-memory OpenBao |
| Object store for artifacts | `seaweedfs.enabled` | SeaweedFS with its S3 API |
| Logs | `logs.enabled` | Loki and Grafana Alloy |
| Metrics and dashboards | `observability.enabled` | Prometheus and Grafana |
| Traces | `tracing.enabled` | Tempo, and sets `EI_OTLP_ENDPOINT` |
| Ingress | `ingress.enabled` | A route from the host to the API |
| API autoscaling | `autoscaling.api` | A HorizontalPodAutoscaler |
| Worker autoscaling | `autoscaling.keda` | KEDA scaling on the queue |

To use the object store, also set `artifactStore.kind: s3`, which points the app at it.

## Use your own service instead

Leave the chart's value off, except for OpenBao, then:

- **Database:** put the external URL in the Secret as `EI_DATABASE_URL`. Any PostgreSQL 14+ works, including a
  CloudNativePG cluster you run yourself.
- **Queue:** put the external AMQP URL in the Secret as `EI_RABBITMQ_URL`. KEDA scales the worker on that queue.
- **Secrets:** create the Secret yourself. To use your own OpenBao, turn `openbao.enabled` on and set
  `openbao.devMode: false`, `openbao.auth: kubernetes` and `openbao.server`. The External Secrets Operator then copies the
  keys in `openbao.keys` into `existingSecret`.
- **Object store:** set `artifactStore.endpointUrl` and `artifactStore.bucket` for any S3-compatible store. Put its
  credentials in the Secret.
- **Logs:** ship the JSON logs to your own system.
- **Metrics:** scrape `/metrics` on the API with your own Prometheus.
- **Traces:** set `EI_OTLP_ENDPOINT` in the config to your OTLP receiver.
- **Ingress:** route to the `ei-…-api` Service with your own ingress or gateway.
- **Autoscaling:** set replica counts.

Each external service is one URL or one set of keys, so swapping it never needs a code change.

> [!WARNING]
> Never serve the API over plain HTTP on a public address. The chart's ingress uses plain HTTP unless `ingress.tls` is
> true with a certificate in `ingress.tlsSecretName`.

## Policies that are off by default

- **`networkPolicy.enabled`** lets only the namespaces in `networkPolicy.apiIngressFrom` reach the API, and none reach the
  worker. It allows DNS and the entries in `networkPolicy.egress` out. Turn it on only with the egress your database,
  queue, secrets and object store need, or the app cannot start.
- **`podDisruptionBudget.enabled`** allows one API or worker pod down at a time.

## When the database migration runs

The migration must run after its Secret and its database exist, so its timing depends on two values:

- **`postgres.enabled: false`:** the migration Job is a pre-install and pre-upgrade hook at weight -5.
- **`postgres.enabled: true`:** it is a post-install and post-upgrade hook instead, because the same install creates the database.
- **`secretsAsPreSync: true`:** the SecretStore and ExternalSecret become hooks at weight -10. Argo CD runs them and the
  migration as PreSync, so the migration starts after `existingSecret` exists.
