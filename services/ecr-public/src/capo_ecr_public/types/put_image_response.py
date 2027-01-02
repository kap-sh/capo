"""Generated from Smithy shape ``com.amazonaws.ecrpublic#PutImageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.image


class PutImageResponse(TypedDict, closed=True):
    image: NotRequired["capo_ecr_public.types.image.Image"]
    """<p>Details of the image uploaded.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutImageResponse:
    out: PutImageResponse = {}  # type: ignore[typeddict-item]
    if data.get("image") is not None:
        import capo_ecr_public.types.image

        out["image"] = capo_ecr_public.types.image._deserialize_aws_json_1_1(
            data["image"]
        )
    return out
