"""Generated from Smithy shape ``com.amazonaws.kiroadmin#AssignmentType``."""

from typing import Literal, TypeAlias

"""The type of a CreateAssignment request."""
AssignmentType: TypeAlias = Literal[
    "ASSIGN_PRINCIPAL",
    "CREATE_POOL",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AssignmentType) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AssignmentType) -> str:
    return value
