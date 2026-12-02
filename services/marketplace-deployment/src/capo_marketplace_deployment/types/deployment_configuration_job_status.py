"""Generated from Smithy shape ``com.amazonaws.marketplacedeployment#DeploymentConfigurationJobStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The status of a deployment configuration job.</p>"""
DeploymentConfigurationJobStatus: TypeAlias = Literal[
    "IN_PROGRESS",
    "SUCCEEDED",
    "FAILED",
]


# --- restJson1 ser/de ---
def serialize_json(value: DeploymentConfigurationJobStatus) -> str:
    return value


def deserialize_json(data: str) -> DeploymentConfigurationJobStatus:
    return cast(DeploymentConfigurationJobStatus, data)
