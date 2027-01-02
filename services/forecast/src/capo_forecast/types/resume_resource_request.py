"""Generated from Smithy shape ``com.amazonaws.forecast#ResumeResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.arn


class ResumeResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_forecast.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the monitor resource to resume.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResumeResourceRequest) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    return out
