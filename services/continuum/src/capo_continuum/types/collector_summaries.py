"""Generated from Smithy shape ``com.amazonaws.continuum#CollectorSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_continuum.types.collector_summary

CollectorSummaries: TypeAlias = list[
    "capo_continuum.types.collector_summary.CollectorSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CollectorSummaries:
    import capo_continuum.types.collector_summary

    out: CollectorSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_continuum.types.collector_summary._deserialize_json(item))
    return out
