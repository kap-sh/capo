"""Generated from Smithy shape ``com.amazonaws.codedeploy#DeploymentWaitReason``."""

from typing import Literal, TypeAlias, cast

"""<p>Why a waiting deployment has not started yet. The valid value is <code>TARGET_BUSY</code>. New values might be added. Treat a value you don't recognize as waiting for an unknown reason.</p>"""
DeploymentWaitReason: TypeAlias = Literal["TARGET_BUSY",]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DeploymentWaitReason) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> DeploymentWaitReason:
    return cast(DeploymentWaitReason, data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeploymentWaitReason) -> str:
    return value


def deserialize_cbor(data: str) -> DeploymentWaitReason:
    return cast(DeploymentWaitReason, data)
