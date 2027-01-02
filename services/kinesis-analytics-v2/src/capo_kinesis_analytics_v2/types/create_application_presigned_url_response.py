"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#CreateApplicationPresignedUrlResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.authorized_url


class CreateApplicationPresignedUrlResponse(TypedDict, closed=True):
    authorized_url: NotRequired[
        "capo_kinesis_analytics_v2.types.authorized_url.AuthorizedUrl"
    ]
    """<p>The URL of the extension.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateApplicationPresignedUrlResponse:
    out: CreateApplicationPresignedUrlResponse = {}  # type: ignore[typeddict-item]
    if data.get("AuthorizedUrl") is not None:
        out["authorized_url"] = data["AuthorizedUrl"]
    return out
