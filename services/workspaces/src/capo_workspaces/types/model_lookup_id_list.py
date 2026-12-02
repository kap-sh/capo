"""Generated from Smithy shape ``com.amazonaws.workspaces#ModelLookupIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.model_id

ModelLookupIdList: TypeAlias = list["capo_workspaces.types.model_id.ModelId"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ModelLookupIdList) -> list:
    return list(value)


def deserialize_aws_json_1_1(data: list) -> ModelLookupIdList:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ModelLookupIdList) -> list:
    return list(value)


def deserialize_cbor(data: list) -> ModelLookupIdList:
    return [item for item in data if item is not None]
