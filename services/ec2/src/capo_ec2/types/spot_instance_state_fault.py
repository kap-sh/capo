"""Generated from Smithy shape ``com.amazonaws.ec2#SpotInstanceStateFault``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string


class SpotInstanceStateFault(TypedDict, closed=True):
    code: NotRequired["capo_ec2.types.string.String"]
    """<p>The reason code for the Spot Instance state change.</p>"""
    message: NotRequired["capo_ec2.types.string.String"]
    """<p>The message for the Spot Instance state change.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> SpotInstanceStateFault:
    out: SpotInstanceStateFault = {}  # type: ignore[typeddict-item]
    child_code = el.find("code")
    if child_code is not None:
        out["code"] = str(child_code.text or "")
    child_message = el.find("message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out
