"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeAnalysisDefinitionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.short_restrictive_resource_id


class DescribeAnalysisDefinitionRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the analysis. You must be using the Amazon Web Services account that the analysis is in.</p>"""
    analysis_id: (
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    )
    """<p>The ID of the analysis that you're describing. The ID is part of the URL of the analysis.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeAnalysisDefinitionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeAnalysisDefinitionRequest:
    out: DescribeAnalysisDefinitionRequest = {}  # type: ignore[typeddict-item]
    if data.get("AwsAccountId") is not None:
        out["aws_account_id"] = data["AwsAccountId"]
    else:
        out["aws_account_id"] = ""
    if data.get("AnalysisId") is not None:
        out["analysis_id"] = data["AnalysisId"]
    else:
        out["analysis_id"] = ""
    return out
