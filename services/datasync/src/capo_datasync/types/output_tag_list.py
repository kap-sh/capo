"""Generated from Smithy shape ``com.amazonaws.datasync#OutputTagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datasync.types.tag_list_entry

OutputTagList: TypeAlias = list["capo_datasync.types.tag_list_entry.TagListEntry"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> OutputTagList:
    import capo_datasync.types.tag_list_entry

    out: OutputTagList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datasync.types.tag_list_entry._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> OutputTagList:
    import capo_datasync.types.tag_list_entry

    out: OutputTagList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datasync.types.tag_list_entry._deserialize_cbor(item))
    return out
