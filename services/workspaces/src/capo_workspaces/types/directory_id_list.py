"""Generated from Smithy shape ``com.amazonaws.workspaces#DirectoryIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.directory_id

DirectoryIdList: TypeAlias = list["capo_workspaces.types.directory_id.DirectoryId"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DirectoryIdList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DirectoryIdList) -> list:
    return list(value)
