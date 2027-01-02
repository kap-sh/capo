"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#StageSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivs_realtime.types.stage_summary

StageSummaryList: TypeAlias = list["capo_ivs_realtime.types.stage_summary.StageSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StageSummaryList:
    import capo_ivs_realtime.types.stage_summary

    out: StageSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ivs_realtime.types.stage_summary._deserialize_json(item))
    return out
