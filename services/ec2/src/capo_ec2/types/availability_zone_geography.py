"""Generated from Smithy shape ``com.amazonaws.ec2#AvailabilityZoneGeography``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string


class AvailabilityZoneGeography(TypedDict, closed=True):
    name: NotRequired["capo_ec2.types.string.String"]
    """<p>The name of the geography, for example, <code>United States of America</code>.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AvailabilityZoneGeography:
    out: AvailabilityZoneGeography = {}  # type: ignore[typeddict-item]
    child_name = el.find("name")
    if child_name is not None:
        out["name"] = str(child_name.text or "")
    return out
