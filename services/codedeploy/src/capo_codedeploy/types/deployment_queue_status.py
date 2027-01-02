"""Generated from Smithy shape ``com.amazonaws.codedeploy#DeploymentQueueStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>Indicates whether deployment queuing is turned on for a deployment group. Valid values are <code>ENABLED</code> and <code>DISABLED</code>.</p>"""
DeploymentQueueStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeploymentQueueStatus) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> DeploymentQueueStatus:
    return cast(DeploymentQueueStatus, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeploymentQueueStatus) -> str:
    return value


def _deserialize_cbor(data: str) -> DeploymentQueueStatus:
    return cast(DeploymentQueueStatus, data)
