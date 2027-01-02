"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListImagesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.images
    import capo_sagemaker.types.next_token


class ListImagesResponse(TypedDict, closed=True):
    images: NotRequired["capo_sagemaker.types.images.Images"]
    """<p>A list of images and their properties.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>A token for getting the next set of images, if there are any.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListImagesResponse:
    out: ListImagesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Images") is not None:
        import capo_sagemaker.types.images

        out["images"] = capo_sagemaker.types.images._deserialize_aws_json_1_1(
            data["Images"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
