"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SpaceDataAccessRoleManagedPolicy``."""

from typing import Literal, TypeAlias, cast

"""An optional AWS managed policy to attach to the space data access role."""
SpaceDataAccessRoleManagedPolicy: TypeAlias = Literal[
    "MODEL_INFERENCE",
    "DEVOPS_AGENT",
    "AWS_INTEGRATION",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SpaceDataAccessRoleManagedPolicy) -> str:
    return value


def deserialize_cbor(data: str) -> SpaceDataAccessRoleManagedPolicy:
    return cast(SpaceDataAccessRoleManagedPolicy, data)
