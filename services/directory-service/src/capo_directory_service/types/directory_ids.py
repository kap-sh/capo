"""Generated from Smithy shape ``com.amazonaws.directoryservice#DirectoryIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_directory_service.types.directory_id

DirectoryIds: TypeAlias = list["capo_directory_service.types.directory_id.DirectoryId"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DirectoryIds) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DirectoryIds) -> list:
    return list(value)
