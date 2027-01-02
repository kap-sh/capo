"""Generated from Smithy shape ``com.amazonaws.kms#KeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kms.types.key_list_entry

KeyList: TypeAlias = list["capo_kms.types.key_list_entry.KeyListEntry"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> KeyList:
    import capo_kms.types.key_list_entry

    out: KeyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kms.types.key_list_entry._deserialize_aws_json_1_1(item))
    return out
