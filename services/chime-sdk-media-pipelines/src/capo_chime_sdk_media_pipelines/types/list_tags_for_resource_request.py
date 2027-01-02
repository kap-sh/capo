"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_media_pipelines.types.amazon_resource_name


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource_arn: (
        "capo_chime_sdk_media_pipelines.types.amazon_resource_name.AmazonResourceName"
    )
    """<p>The ARN of the media pipeline associated with any tags. The ARN consists of the pipeline's region, resource ID, and pipeline ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    return out
