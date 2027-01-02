"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeImagesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.image_list
    import capo_ec2.types.string


class DescribeImagesResult(TypedDict, closed=True):
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to include in another request to get the next page of items. This value is <code>null</code> when there are no more items to return.</p>"""
    images: NotRequired["capo_ec2.types.image_list.ImageList"]
    """<p>Information about the images.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeImagesResult:
    out: DescribeImagesResult = {}  # type: ignore[typeddict-item]
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    child_images = el.find("imagesSet")
    if child_images is not None:
        import capo_ec2.types.image_list

        out["images"] = capo_ec2.types.image_list._deserialize_ec2_query(child_images)
    return out
