"""Generated from Smithy shape ``com.amazonaws.codedeploy#DeploymentPriority``."""

from typing import Literal, TypeAlias, cast

"""<p>The priority of a deployment. Valid values are <code>NORMAL</code> (the default) and <code>EXPEDITED</code>.</p>"""
DeploymentPriority: TypeAlias = Literal[
    "NORMAL",
    "EXPEDITED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeploymentPriority) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> DeploymentPriority:
    return cast(DeploymentPriority, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeploymentPriority) -> str:
    return value


def _deserialize_cbor(data: str) -> DeploymentPriority:
    return cast(DeploymentPriority, data)
