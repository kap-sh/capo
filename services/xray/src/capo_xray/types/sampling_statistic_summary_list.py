"""Generated from Smithy shape ``com.amazonaws.xray#SamplingStatisticSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.sampling_statistic_summary

SamplingStatisticSummaryList: TypeAlias = list[
    "capo_xray.types.sampling_statistic_summary.SamplingStatisticSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SamplingStatisticSummaryList:
    import capo_xray.types.sampling_statistic_summary

    out: SamplingStatisticSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_xray.types.sampling_statistic_summary._deserialize_json(item))
    return out
