"""Generated from Smithy shape ``com.amazonaws.novaact#ModelSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_nova_act.types.model_summary

ModelSummaries: TypeAlias = list["capo_nova_act.types.model_summary.ModelSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ModelSummaries:
    import capo_nova_act.types.model_summary

    out: ModelSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_nova_act.types.model_summary._deserialize_json(item))
    return out
