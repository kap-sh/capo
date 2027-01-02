"""Generated from Smithy shape ``com.amazonaws.cloudfront#KeyGroupSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element
from capo_cloudfront.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cloudfront.types.key_group


class KeyGroupSummary(TypedDict, closed=True):
    key_group: "capo_cloudfront.types.key_group.KeyGroup"
    """<p>A key group.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> KeyGroupSummary:
    out: KeyGroupSummary = {}  # type: ignore[typeddict-item]
    child_key_group = el.find("KeyGroup")
    if child_key_group is not None:
        import capo_cloudfront.types.key_group

        out["key_group"] = capo_cloudfront.types.key_group._deserialize_xml(
            child_key_group
        )
    else:
        raise DeserializationError("KeyGroupSummary.key_group required")
    return out
