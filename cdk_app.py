#!/usr/bin/env python3
import os

import aws_cdk as cdk

from platform_stack import PlatformStack

app = cdk.App()
PlatformStack(
    app,
    "PlatformStack",
    env=cdk.Environment(
        account=os.environ["CDK_DEFAULT_ACCOUNT"],
        region=os.environ["CDK_DEFAULT_REGION"],
    ),
)
app.synth()
