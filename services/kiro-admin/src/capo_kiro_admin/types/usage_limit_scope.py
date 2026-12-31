"""Generated from Smithy shape ``com.amazonaws.kiroadmin#UsageLimitScope``."""

from typing import Literal, TypeAlias, cast

"""What a usage limit applies to: `POOL` for the whole credit pool, `GROUP` for the users in a group, or `USER` for one user."""
UsageLimitScope: TypeAlias = Literal[
    "POOL",
    "GROUP",
    "USER",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: UsageLimitScope) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> UsageLimitScope:
    return cast(UsageLimitScope, data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: UsageLimitScope) -> str:
    return value


def deserialize_cbor(data: str) -> UsageLimitScope:
    return cast(UsageLimitScope, data)
