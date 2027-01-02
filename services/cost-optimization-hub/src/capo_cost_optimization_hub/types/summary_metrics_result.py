"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#SummaryMetricsResult``."""

from typing_extensions import NotRequired, TypedDict


class SummaryMetricsResult(TypedDict, closed=True):
    savings_percentage: NotRequired["str"]
    """<p>The savings percentage based on your Amazon Web Services spend over the past 30 days.</p> <note> <p>Savings percentage is only supported when filtering by Region, account ID, or tags.</p> </note>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> SummaryMetricsResult:
    out: SummaryMetricsResult = {}  # type: ignore[typeddict-item]
    if data.get("savingsPercentage") is not None:
        out["savings_percentage"] = data["savingsPercentage"]
    return out
