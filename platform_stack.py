from aws_cdk import (
    Stack,
    aws_certificatemanager as acm,
    aws_route53 as route53,
    aws_ssm as ssm,
)
from constructs import Construct


class PlatformStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        zone = route53.HostedZone.from_lookup(
            self, "Zone", domain_name="jamestrachy.com"
        )

        cert = acm.DnsValidatedCertificate(
            self,
            "WildcardCert",
            domain_name="*.jamestrachy.com",
            hosted_zone=zone,
            region="us-east-1",
        )

        ssm.StringParameter(
            self,
            "HostedZoneIdParam",
            parameter_name="/platform/hosted-zone-id",
            string_value=zone.hosted_zone_id,
        )

        ssm.StringParameter(
            self,
            "HostedZoneNameParam",
            parameter_name="/platform/hosted-zone-name",
            string_value=zone.zone_name,
        )

        ssm.StringParameter(
            self,
            "WildcardCertArnParam",
            parameter_name="/platform/wildcard-cert-arn",
            string_value=cert.certificate_arn,
        )
