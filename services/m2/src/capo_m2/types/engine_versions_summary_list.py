"""Generated from Smithy shape ``com.amazonaws.m2#EngineVersionsSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_m2.types.engine_versions_summary

EngineVersionsSummaryList: TypeAlias = list[
    "capo_m2.types.engine_versions_summary.EngineVersionsSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EngineVersionsSummaryList:
    import capo_m2.types.engine_versions_summary

    out: EngineVersionsSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_m2.types.engine_versions_summary._deserialize_json(item))
    return out
