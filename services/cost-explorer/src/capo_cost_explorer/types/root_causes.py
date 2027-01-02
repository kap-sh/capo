"""Generated from Smithy shape ``com.amazonaws.costexplorer#RootCauses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.root_cause

RootCauses: TypeAlias = list["capo_cost_explorer.types.root_cause.RootCause"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RootCauses:
    import capo_cost_explorer.types.root_cause

    out: RootCauses = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cost_explorer.types.root_cause._deserialize_aws_json_1_1(item))
    return out
