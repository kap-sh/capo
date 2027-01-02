"""Generated from Smithy shape ``com.amazonaws.forecast#CreateExplainabilityExportResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.arn


class CreateExplainabilityExportResponse(TypedDict, closed=True):
    explainability_export_arn: NotRequired["capo_forecast.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the export.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateExplainabilityExportResponse:
    out: CreateExplainabilityExportResponse = {}  # type: ignore[typeddict-item]
    if data.get("ExplainabilityExportArn") is not None:
        out["explainability_export_arn"] = data["ExplainabilityExportArn"]
    return out
