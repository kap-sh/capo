"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#CompositionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivs_realtime.types.composition_summary

CompositionSummaryList: TypeAlias = list[
    "capo_ivs_realtime.types.composition_summary.CompositionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CompositionSummaryList:
    import capo_ivs_realtime.types.composition_summary

    out: CompositionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ivs_realtime.types.composition_summary._deserialize_json(item))
    return out
