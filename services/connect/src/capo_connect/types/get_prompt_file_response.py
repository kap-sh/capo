"""Generated from Smithy shape ``com.amazonaws.connect#GetPromptFileResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.prompt_presigned_url
    import capo_connect.types.region_name
    import capo_connect.types.timestamp


class GetPromptFileResponse(TypedDict, closed=True):
    prompt_presigned_url: NotRequired[
        "capo_connect.types.prompt_presigned_url.PromptPresignedUrl"
    ]
    """<p>A generated URL to the prompt that can be given to an unauthorized user so they can access the prompt in S3.</p>"""
    last_modified_time: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp when this resource was last modified.</p>"""
    last_modified_region: NotRequired["capo_connect.types.region_name.RegionName"]
    """<p>The Amazon Web Services Region where this resource was last modified.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetPromptFileResponse:
    out: GetPromptFileResponse = {}  # type: ignore[typeddict-item]
    if data.get("PromptPresignedUrl") is not None:
        out["prompt_presigned_url"] = data["PromptPresignedUrl"]
    if data.get("LastModifiedTime") is not None:
        import capo_connect.types.timestamp

        out["last_modified_time"] = capo_connect.types.timestamp._deserialize_json(
            data["LastModifiedTime"]
        )
    if data.get("LastModifiedRegion") is not None:
        out["last_modified_region"] = data["LastModifiedRegion"]
    return out
