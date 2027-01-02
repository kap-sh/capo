"""Generated from Smithy shape ``com.amazonaws.forecast#CreateWhatIfAnalysisResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.arn


class CreateWhatIfAnalysisResponse(TypedDict, closed=True):
    what_if_analysis_arn: NotRequired["capo_forecast.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the what-if analysis.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateWhatIfAnalysisResponse:
    out: CreateWhatIfAnalysisResponse = {}  # type: ignore[typeddict-item]
    if data.get("WhatIfAnalysisArn") is not None:
        out["what_if_analysis_arn"] = data["WhatIfAnalysisArn"]
    return out
