# Kustomize overlays

Use these files to deploy with Kustomize instead of Helm.

## Deploy

1. Create a Secret named `ei-secrets` in the overlay's namespace. `docs/DEPLOYMENT.md` lists its keys.
2. Set the overlay's `images` entry to the registry you use. The image it names now is a placeholder repository.
3. Apply the overlay:

```bash
kubectl apply -k deploy/kustomize/overlays/prod
```

## What each part does

- `overlays/dev` and `overlays/prod` set the namespace, the replica counts and the image tag.
- `base/resources.yaml` is generated from the Helm chart's defaults by `render-base.sh`, so Kustomize and Helm agree. Do
  not edit it by hand: a test fails if it has drifted from the chart.
