"""Generated from Smithy shape ``com.amazonaws.ssm#OpsEntityItemEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.ops_entity_item_entry

OpsEntityItemEntryList: TypeAlias = list[
    "capo_ssm.types.ops_entity_item_entry.OpsEntityItemEntry"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> OpsEntityItemEntryList:
    import capo_ssm.types.ops_entity_item_entry

    out: OpsEntityItemEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm.types.ops_entity_item_entry._deserialize_aws_json_1_1(item))
    return out
