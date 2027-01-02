"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.tag_arn


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_customer_profiles.types.tag_arn.TagArn"
    """<p>The ARN of the resource for which you want to view tags.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    return out
