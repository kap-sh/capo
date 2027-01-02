"""Generated from Smithy shape ``com.amazonaws.novaact#ActSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_nova_act.types.act_summary

ActSummaries: TypeAlias = list["capo_nova_act.types.act_summary.ActSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ActSummaries:
    import capo_nova_act.types.act_summary

    out: ActSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_nova_act.types.act_summary._deserialize_json(item))
    return out
