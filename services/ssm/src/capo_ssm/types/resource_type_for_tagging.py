"""Generated from Smithy shape ``com.amazonaws.ssm#ResourceTypeForTagging``."""

from typing import Literal, TypeAlias

ResourceTypeForTagging: TypeAlias = Literal[
    "Document",
    "ManagedInstance",
    "MaintenanceWindow",
    "Parameter",
    "PatchBaseline",
    "OpsItem",
    "OpsMetadata",
    "Automation",
    "Association",
    "CloudConnector",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResourceTypeForTagging) -> str:
    return value
