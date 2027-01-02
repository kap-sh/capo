"""Generated from Smithy shape ``com.amazonaws.codedeploy#DeploymentWaitType``."""

from typing import Literal, TypeAlias

DeploymentWaitType: TypeAlias = Literal[
    "READY_WAIT",
    "TERMINATION_WAIT",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeploymentWaitType) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeploymentWaitType) -> str:
    return value
