"""Generated from Smithy shape ``com.amazonaws.costexplorer#Groups``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.group

Groups: TypeAlias = list["capo_cost_explorer.types.group.Group"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Groups:
    import capo_cost_explorer.types.group

    out: Groups = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cost_explorer.types.group._deserialize_aws_json_1_1(item))
    return out
