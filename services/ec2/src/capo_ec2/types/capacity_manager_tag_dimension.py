"""Generated from Smithy shape ``com.amazonaws.ec2#CapacityManagerTagDimension``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string


class CapacityManagerTagDimension(TypedDict, closed=True):
    key: NotRequired["capo_ec2.types.string.String"]
    """<p> The tag key. </p>"""
    value: NotRequired["capo_ec2.types.string.String"]
    """<p> The tag value. </p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CapacityManagerTagDimension:
    out: CapacityManagerTagDimension = {}  # type: ignore[typeddict-item]
    child_key = el.find("key")
    if child_key is not None:
        out["key"] = str(child_key.text or "")
    child_value = el.find("value")
    if child_value is not None:
        out["value"] = str(child_value.text or "")
    return out
