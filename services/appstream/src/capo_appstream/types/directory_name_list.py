"""Generated from Smithy shape ``com.amazonaws.appstream#DirectoryNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appstream.types.directory_name

DirectoryNameList: TypeAlias = list["capo_appstream.types.directory_name.DirectoryName"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DirectoryNameList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DirectoryNameList) -> list:
    return list(value)
