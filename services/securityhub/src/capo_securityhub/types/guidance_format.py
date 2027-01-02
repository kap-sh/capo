"""Generated from Smithy shape ``com.amazonaws.securityhub#GuidanceFormat``."""

from typing import Literal, TypeAlias

GuidanceFormat: TypeAlias = Literal[
    "All",
    "AwsCli",
    "Cli",
    "Python",
    "Terraform",
    "Cdk",
    "CloudFormation",
    "IaC",
    "Template",
]


# --- restJson1 ser/de ---
def _serialize_json(value: GuidanceFormat) -> str:
    return value
