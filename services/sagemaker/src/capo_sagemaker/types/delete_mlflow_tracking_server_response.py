"""Generated from Smithy shape ``com.amazonaws.sagemaker#DeleteMlflowTrackingServerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.tracking_server_arn


class DeleteMlflowTrackingServerResponse(TypedDict, closed=True):
    tracking_server_arn: NotRequired[
        "capo_sagemaker.types.tracking_server_arn.TrackingServerArn"
    ]
    """<p>A <code>TrackingServerArn</code> object, the ARN of the tracking server that is deleted if successfully found.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteMlflowTrackingServerResponse:
    out: DeleteMlflowTrackingServerResponse = {}  # type: ignore[typeddict-item]
    if data.get("TrackingServerArn") is not None:
        out["tracking_server_arn"] = data["TrackingServerArn"]
    return out
