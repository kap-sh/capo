"""Generated from Smithy shape ``com.amazonaws.forecast#WhatIfAnalyses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_forecast.types.what_if_analysis_summary

WhatIfAnalyses: TypeAlias = list[
    "capo_forecast.types.what_if_analysis_summary.WhatIfAnalysisSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> WhatIfAnalyses:
    import capo_forecast.types.what_if_analysis_summary

    out: WhatIfAnalyses = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_forecast.types.what_if_analysis_summary._deserialize_aws_json_1_1(item)
        )
    return out
