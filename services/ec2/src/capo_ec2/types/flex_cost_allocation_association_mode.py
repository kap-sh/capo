"""Generated from Smithy shape ``com.amazonaws.ec2#FlexCostAllocationAssociationMode``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

"""<p>The mode of a policy association. Valid values:</p> <ul> <li> <p> <code>direct</code> - The policy is associated with specific resources by resource ID.</p> </li> <li> <p> <code>scope</code> - The policy is associated with a scope of resources.</p> </li> </ul>"""
FlexCostAllocationAssociationMode: TypeAlias = Literal[
    "direct",
    "scope",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> FlexCostAllocationAssociationMode:
    return cast(FlexCostAllocationAssociationMode, text)


def _deserialize_ec2_query(el: Element) -> FlexCostAllocationAssociationMode:
    return _from_ec2_query_text(el.text or "")
