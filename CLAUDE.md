# jt-com-infra

Shared infrastructure for apps hosted on jamestrachy.com subdomains.

## Commands

- `npx aws-cdk deploy PlatformStack` — deploy to AWS (us-east-1)
- `npx aws-cdk destroy PlatformStack` — tear down
- `pip install -r requirements.txt` — install dependencies

## What it manages

- Route 53 hosted zone lookup for `jamestrachy.com`
- Wildcard ACM certificate for `*.jamestrachy.com` (us-east-1, required by CloudFront)
- SSM parameters exporting zone ID, zone name, and cert ARN for consumer app repos

## SSM Parameters

- `/platform/hosted-zone-id` — Route 53 hosted zone ID
- `/platform/hosted-zone-name` — Zone name (`jamestrachy.com`)
- `/platform/wildcard-cert-arn` — Wildcard cert ARN

## Consumer pattern

App repos import these SSM params at CDK synth time to create their own CloudFront distributions and DNS records without duplicating zone/cert logic.
