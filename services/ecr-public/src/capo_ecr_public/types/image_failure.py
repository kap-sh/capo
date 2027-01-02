"""Generated from Smithy shape ``com.amazonaws.ecrpublic#ImageFailure``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.image_failure_code
    import capo_ecr_public.types.image_failure_reason
    import capo_ecr_public.types.image_identifier


class ImageFailure(TypedDict, closed=True):
    image_id: NotRequired["capo_ecr_public.types.image_identifier.ImageIdentifier"]
    """<p>The image ID that's associated with the failure.</p>"""
    failure_code: NotRequired[
        "capo_ecr_public.types.image_failure_code.ImageFailureCode"
    ]
    """<p>The code that's associated with the failure.</p>"""
    failure_reason: NotRequired[
        "capo_ecr_public.types.image_failure_reason.ImageFailureReason"
    ]
    """<p>The reason for the failure.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ImageFailure:
    out: ImageFailure = {}  # type: ignore[typeddict-item]
    if data.get("imageId") is not None:
        import capo_ecr_public.types.image_identifier

        out["image_id"] = (
            capo_ecr_public.types.image_identifier._deserialize_aws_json_1_1(
                data["imageId"]
            )
        )
    if data.get("failureCode") is not None:
        import capo_ecr_public.types.image_failure_code

        out["failure_code"] = (
            capo_ecr_public.types.image_failure_code._deserialize_aws_json_1_1(
                data["failureCode"]
            )
        )
    if data.get("failureReason") is not None:
        out["failure_reason"] = data["failureReason"]
    return out
