"""Generated from Smithy shape ``com.amazonaws.gamelift#ContainerFleetStatus``."""

from typing import Literal, TypeAlias, cast

ContainerFleetStatus: TypeAlias = Literal[
    "PENDING",
    "CREATING",
    "CREATED",
    "ACTIVATING",
    "ACTIVE",
    "UPDATING",
    "DELETING",
    "EXPIRED",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> ContainerFleetStatus:
    return cast(ContainerFleetStatus, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> ContainerFleetStatus:
    return cast(ContainerFleetStatus, data)
