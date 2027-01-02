"""Generated from Smithy shape ``com.amazonaws.kiroadmin#PrincipalType``."""

from typing import Literal, TypeAlias, cast

"""Whether a principal ID is for a user or a group."""
PrincipalType: TypeAlias = Literal[
    "USER",
    "GROUP",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: PrincipalType) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> PrincipalType:
    return cast(PrincipalType, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PrincipalType) -> str:
    return value


def _deserialize_cbor(data: str) -> PrincipalType:
    return cast(PrincipalType, data)
