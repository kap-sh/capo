"""Generated from Smithy shape ``com.amazonaws.kendra#ConflictingItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.conflicting_item

ConflictingItems: TypeAlias = list["capo_kendra.types.conflicting_item.ConflictingItem"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ConflictingItems:
    import capo_kendra.types.conflicting_item

    out: ConflictingItems = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kendra.types.conflicting_item._deserialize_aws_json_1_1(item))
    return out
