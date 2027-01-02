"""Generated from Smithy shape ``com.amazonaws.ec2#AlternatePathHint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string


class AlternatePathHint(TypedDict, closed=True):
    component_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the component.</p>"""
    component_arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the component.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AlternatePathHint:
    out: AlternatePathHint = {}  # type: ignore[typeddict-item]
    child_component_id = el.find("componentId")
    if child_component_id is not None:
        out["component_id"] = str(child_component_id.text or "")
    child_component_arn = el.find("componentArn")
    if child_component_arn is not None:
        out["component_arn"] = str(child_component_arn.text or "")
    return out
