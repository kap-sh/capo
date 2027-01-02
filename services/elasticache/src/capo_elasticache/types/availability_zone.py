"""Generated from Smithy shape ``com.amazonaws.elasticache#AvailabilityZone``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.string


class AvailabilityZone(TypedDict, closed=True):
    name: NotRequired["capo_elasticache.types.string.String"]
    """<p>The name of the Availability Zone.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> AvailabilityZone:
    out: AvailabilityZone = {}  # type: ignore[typeddict-item]
    child_name = el.find("Name")
    if child_name is not None:
        out["name"] = str(child_name.text or "")
    return out
