"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#AssociationState``."""

from typing import Literal, TypeAlias, cast

AssociationState: TypeAlias = Literal[
    "ACTIVE",
    "UPDATE_PENDING",
    "DELETE_PENDING",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: AssociationState) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> AssociationState:
    return cast(AssociationState, data)
