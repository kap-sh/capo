"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreatePresignedDomainUrlResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.presigned_domain_url


class CreatePresignedDomainUrlResponse(TypedDict, closed=True):
    authorized_url: NotRequired[
        "capo_sagemaker.types.presigned_domain_url.PresignedDomainUrl"
    ]
    """<p>The presigned URL.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreatePresignedDomainUrlResponse:
    out: CreatePresignedDomainUrlResponse = {}  # type: ignore[typeddict-item]
    if data.get("AuthorizedUrl") is not None:
        out["authorized_url"] = data["AuthorizedUrl"]
    return out
