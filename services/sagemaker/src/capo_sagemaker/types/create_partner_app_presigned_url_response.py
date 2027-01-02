"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreatePartnerAppPresignedUrlResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.string2048


class CreatePartnerAppPresignedUrlResponse(TypedDict, closed=True):
    url: NotRequired["capo_sagemaker.types.string2048.String2048"]
    """<p>The presigned URL that you can use to access the SageMaker Partner AI App.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreatePartnerAppPresignedUrlResponse:
    out: CreatePartnerAppPresignedUrlResponse = {}  # type: ignore[typeddict-item]
    if data.get("Url") is not None:
        out["url"] = data["Url"]
    return out
