"""Generated from Smithy shape ``com.amazonaws.forecast#DeleteExplainabilityExportRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.arn


class DeleteExplainabilityExportRequest(TypedDict, closed=True):
    explainability_export_arn: "capo_forecast.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the Explainability export to delete. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteExplainabilityExportRequest) -> dict:
    out: dict = {}
    out["ExplainabilityExportArn"] = value["explainability_export_arn"]
    return out
