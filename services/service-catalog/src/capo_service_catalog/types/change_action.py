"""Generated from Smithy shape ``com.amazonaws.servicecatalog#ChangeAction``."""

from typing import Literal, TypeAlias, cast

ChangeAction: TypeAlias = Literal[
    "ADD",
    "MODIFY",
    "REMOVE",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> ChangeAction:
    return cast(ChangeAction, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> ChangeAction:
    return cast(ChangeAction, data)
