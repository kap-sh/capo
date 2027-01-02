"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#IntegrationType``."""

from typing import Literal, TypeAlias, cast

"""The type of external system that an integration connects to, such as a source of configuration data, a messaging destination, or a model provider."""
IntegrationType: TypeAlias = Literal[
    "AWS_CONFIG_SLREC",
    "AWS_CONFIG_AZURE_SLREC",
    "GITHUB",
    "SLACK",
    "EXTERNAL_AGENT",
    "AWS_INTEGRATION",
    "PAGERDUTY",
    "GITHUB_ENTERPRISE",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: IntegrationType) -> str:
    return value


def _deserialize_cbor(data: str) -> IntegrationType:
    return cast(IntegrationType, data)
