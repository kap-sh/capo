"""Generated from Smithy shape ``com.amazonaws.qbusiness#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.amazon_resource_name


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_qbusiness.types.amazon_resource_name.AmazonResourceName"
    """<p>The Amazon Resource Name (ARN) of the Amazon Q Business application or data source to get a list of tags for.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    return out
