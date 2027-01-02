"""Generated from Smithy shape ``com.amazonaws.costexplorer#TagValuesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.tag_values

TagValuesList: TypeAlias = list["capo_cost_explorer.types.tag_values.TagValues"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TagValuesList:
    import capo_cost_explorer.types.tag_values

    out: TagValuesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cost_explorer.types.tag_values._deserialize_aws_json_1_1(item))
    return out
