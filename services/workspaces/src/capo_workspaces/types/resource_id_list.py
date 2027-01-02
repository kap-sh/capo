"""Generated from Smithy shape ``com.amazonaws.workspaces#ResourceIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.non_empty_string

ResourceIdList: TypeAlias = list[
    "capo_workspaces.types.non_empty_string.NonEmptyString"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResourceIdList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ResourceIdList) -> list:
    return list(value)
