"""Generated from Smithy shape ``com.amazonaws.marketplacedeployment#DeploymentConfigurationJobErrorCode``."""

from typing import Literal, TypeAlias, cast

"""<p>The error code that describes why a deployment configuration job failed.</p>"""
DeploymentConfigurationJobErrorCode: TypeAlias = Literal[
    "FULFILLMENT_URL_UNREACHABLE",
    "INTERNAL_ERROR",
    "ENDPOINT_INVALID",
]


# --- restJson1 ser/de ---
def serialize_json(value: DeploymentConfigurationJobErrorCode) -> str:
    return value


def deserialize_json(data: str) -> DeploymentConfigurationJobErrorCode:
    return cast(DeploymentConfigurationJobErrorCode, data)
