"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceTypeInfoFromInstanceRequirements``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string


class InstanceTypeInfoFromInstanceRequirements(TypedDict, closed=True):
    instance_type: NotRequired["capo_ec2.types.string.String"]
    """<p>The matching instance type.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> InstanceTypeInfoFromInstanceRequirements:
    out: InstanceTypeInfoFromInstanceRequirements = {}  # type: ignore[typeddict-item]
    child_instance_type = el.find("instanceType")
    if child_instance_type is not None:
        out["instance_type"] = str(child_instance_type.text or "")
    return out
