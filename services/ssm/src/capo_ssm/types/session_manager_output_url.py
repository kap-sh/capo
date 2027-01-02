"""Generated from Smithy shape ``com.amazonaws.ssm#SessionManagerOutputUrl``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.session_manager_cloud_watch_output_url
    import capo_ssm.types.session_manager_s3_output_url


class SessionManagerOutputUrl(TypedDict, closed=True):
    s3_output_url: NotRequired[
        "capo_ssm.types.session_manager_s3_output_url.SessionManagerS3OutputUrl"
    ]
    """<p>Reserved for future use.</p>"""
    cloud_watch_output_url: NotRequired[
        "capo_ssm.types.session_manager_cloud_watch_output_url.SessionManagerCloudWatchOutputUrl"
    ]
    """<p>Reserved for future use.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SessionManagerOutputUrl:
    out: SessionManagerOutputUrl = {}  # type: ignore[typeddict-item]
    if data.get("S3OutputUrl") is not None:
        out["s3_output_url"] = data["S3OutputUrl"]
    if data.get("CloudWatchOutputUrl") is not None:
        out["cloud_watch_output_url"] = data["CloudWatchOutputUrl"]
    return out
