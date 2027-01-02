"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeFastLaunchImagesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.describe_fast_launch_images_success_set
    import capo_ec2.types.next_token


class DescribeFastLaunchImagesResult(TypedDict, closed=True):
    fast_launch_images: NotRequired[
        "capo_ec2.types.describe_fast_launch_images_success_set.DescribeFastLaunchImagesSuccessSet"
    ]
    """<p>A collection of details about the fast-launch enabled Windows images that meet the requested criteria.</p>"""
    next_token: NotRequired["capo_ec2.types.next_token.NextToken"]
    """<p>The token to include in another request to get the next page of items. This value is <code>null</code> when there are no more items to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeFastLaunchImagesResult:
    out: DescribeFastLaunchImagesResult = {}  # type: ignore[typeddict-item]
    child_fast_launch_images = el.find("fastLaunchImageSet")
    if child_fast_launch_images is not None:
        import capo_ec2.types.describe_fast_launch_images_success_set

        out["fast_launch_images"] = (
            capo_ec2.types.describe_fast_launch_images_success_set._deserialize_ec2_query(
                child_fast_launch_images
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
