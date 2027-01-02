"""Generated from Smithy shape ``com.amazonaws.ec2#EfaInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.maximum_efa_interfaces


class EfaInfo(TypedDict, closed=True):
    maximum_efa_interfaces: NotRequired[
        "capo_ec2.types.maximum_efa_interfaces.MaximumEfaInterfaces"
    ]
    """<p>The maximum number of Elastic Fabric Adapters for the instance type.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> EfaInfo:
    out: EfaInfo = {}  # type: ignore[typeddict-item]
    child_maximum_efa_interfaces = el.find("maximumEfaInterfaces")
    if child_maximum_efa_interfaces is not None:
        out["maximum_efa_interfaces"] = int(child_maximum_efa_interfaces.text or "")
    return out
