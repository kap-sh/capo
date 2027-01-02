"""Generated from Smithy shape ``com.amazonaws.ec2#HibernationOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean


class HibernationOptions(TypedDict, closed=True):
    configured: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>If <code>true</code>, your instance is enabled for hibernation; otherwise, it is not enabled for hibernation.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> HibernationOptions:
    out: HibernationOptions = {}  # type: ignore[typeddict-item]
    child_configured = el.find("configured")
    if child_configured is not None:
        out["configured"] = (child_configured.text or "").lower() == "true"
    return out
