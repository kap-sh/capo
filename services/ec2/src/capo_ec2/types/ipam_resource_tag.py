"""Generated from Smithy shape ``com.amazonaws.ec2#IpamResourceTag``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string


class IpamResourceTag(TypedDict, closed=True):
    key: NotRequired["capo_ec2.types.string.String"]
    """<p>The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.</p>"""
    value: NotRequired["capo_ec2.types.string.String"]
    """<p>The value of the tag.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> IpamResourceTag:
    out: IpamResourceTag = {}  # type: ignore[typeddict-item]
    child_key = el.find("key")
    if child_key is not None:
        out["key"] = str(child_key.text or "")
    child_value = el.find("value")
    if child_value is not None:
        out["value"] = str(child_value.text or "")
    return out
