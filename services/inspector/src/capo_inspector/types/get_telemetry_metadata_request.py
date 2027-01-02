"""Generated from Smithy shape ``com.amazonaws.inspector#GetTelemetryMetadataRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_inspector.types.arn


class GetTelemetryMetadataRequest(TypedDict, closed=True):
    assessment_run_arn: "capo_inspector.types.arn.Arn"
    """<p>The ARN that specifies the assessment run that has the telemetry data that you want to obtain.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetTelemetryMetadataRequest) -> dict:
    out: dict = {}
    out["assessmentRunArn"] = value["assessment_run_arn"]
    return out
