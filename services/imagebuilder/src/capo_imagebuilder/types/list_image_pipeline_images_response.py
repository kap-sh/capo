"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ListImagePipelineImagesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.image_summary_list
    import capo_imagebuilder.types.non_empty_string
    import capo_imagebuilder.types.pagination_token


class ListImagePipelineImagesResponse(TypedDict, closed=True):
    request_id: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The request ID that uniquely identifies this request.</p>"""
    image_summary_list: NotRequired[
        "capo_imagebuilder.types.image_summary_list.ImageSummaryList"
    ]
    """<p>The list of images built by this pipeline.</p>"""
    next_token: NotRequired["capo_imagebuilder.types.pagination_token.PaginationToken"]
    """<p>The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListImagePipelineImagesResponse:
    out: ListImagePipelineImagesResponse = {}  # type: ignore[typeddict-item]
    if data.get("requestId") is not None:
        out["request_id"] = data["requestId"]
    if data.get("imageSummaryList") is not None:
        import capo_imagebuilder.types.image_summary_list

        out["image_summary_list"] = (
            capo_imagebuilder.types.image_summary_list._deserialize_json(
                data["imageSummaryList"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
