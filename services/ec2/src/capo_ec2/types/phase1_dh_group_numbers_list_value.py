"""Generated from Smithy shape ``com.amazonaws.ec2#Phase1DHGroupNumbersListValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.integer


class Phase1DHGroupNumbersListValue(TypedDict, closed=True):
    value: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The Diffie-Hellmann group number.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> Phase1DHGroupNumbersListValue:
    out: Phase1DHGroupNumbersListValue = {}  # type: ignore[typeddict-item]
    child_value = el.find("value")
    if child_value is not None:
        out["value"] = int(child_value.text or "")
    return out
