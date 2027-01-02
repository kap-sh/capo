"""Generated from Smithy shape ``com.amazonaws.ec2#FleetLaunchTemplateOverridesList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.fleet_launch_template_overrides

FleetLaunchTemplateOverridesList: TypeAlias = list[
    "capo_ec2.types.fleet_launch_template_overrides.FleetLaunchTemplateOverrides"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> FleetLaunchTemplateOverridesList:
    import capo_ec2.types.fleet_launch_template_overrides

    out: FleetLaunchTemplateOverridesList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.fleet_launch_template_overrides._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> FleetLaunchTemplateOverridesList:
    import capo_ec2.types.fleet_launch_template_overrides

    out: FleetLaunchTemplateOverridesList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.fleet_launch_template_overrides._deserialize_ec2_query(child)
        )
    return out
