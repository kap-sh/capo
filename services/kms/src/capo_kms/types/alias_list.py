"""Generated from Smithy shape ``com.amazonaws.kms#AliasList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kms.types.alias_list_entry

AliasList: TypeAlias = list["capo_kms.types.alias_list_entry.AliasListEntry"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AliasList:
    import capo_kms.types.alias_list_entry

    out: AliasList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kms.types.alias_list_entry._deserialize_aws_json_1_1(item))
    return out
