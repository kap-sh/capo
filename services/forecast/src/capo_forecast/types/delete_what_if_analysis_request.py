"""Generated from Smithy shape ``com.amazonaws.forecast#DeleteWhatIfAnalysisRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.arn


class DeleteWhatIfAnalysisRequest(TypedDict, closed=True):
    what_if_analysis_arn: "capo_forecast.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the what-if analysis that you want to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteWhatIfAnalysisRequest) -> dict:
    out: dict = {}
    out["WhatIfAnalysisArn"] = value["what_if_analysis_arn"]
    return out
