"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticModelIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.model_id

AgenticModelIdList: TypeAlias = list["capo_workspaces.types.model_id.ModelId"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgenticModelIdList) -> list:
    return list(value)


def deserialize_aws_json_1_1(data: list) -> AgenticModelIdList:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticModelIdList) -> list:
    return list(value)


def deserialize_cbor(data: list) -> AgenticModelIdList:
    return [item for item in data if item is not None]
