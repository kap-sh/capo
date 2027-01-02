"""Generated from Smithy shape ``com.amazonaws.ec2#GetImageAncestryResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.image_ancestry_entry_list


class GetImageAncestryResult(TypedDict, closed=True):
    image_ancestry_entries: NotRequired[
        "capo_ec2.types.image_ancestry_entry_list.ImageAncestryEntryList"
    ]
    """<p>A list of entries in the AMI ancestry chain, from the specified AMI to the root AMI.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> GetImageAncestryResult:
    out: GetImageAncestryResult = {}  # type: ignore[typeddict-item]
    child_image_ancestry_entries = el.find("imageAncestryEntrySet")
    if child_image_ancestry_entries is not None:
        import capo_ec2.types.image_ancestry_entry_list

        out["image_ancestry_entries"] = (
            capo_ec2.types.image_ancestry_entry_list._deserialize_ec2_query(
                child_image_ancestry_entries
            )
        )
    return out
