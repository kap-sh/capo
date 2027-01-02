"""Generated from Smithy shape ``com.amazonaws.workspaces#AccountModelIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.model_id

AccountModelIdList: TypeAlias = list["capo_workspaces.types.model_id.ModelId"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AccountModelIdList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AccountModelIdList) -> list:
    return list(value)
