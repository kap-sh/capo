"""Generated from Smithy shape ``com.amazonaws.autoscaling#AutoScalingGroups``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.auto_scaling_group

AutoScalingGroups: TypeAlias = list[
    "capo_auto_scaling.types.auto_scaling_group.AutoScalingGroup"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> AutoScalingGroups:
    import capo_auto_scaling.types.auto_scaling_group

    out: AutoScalingGroups = []
    for child in el.findall("member"):
        out.append(capo_auto_scaling.types.auto_scaling_group._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> AutoScalingGroups:
    import capo_auto_scaling.types.auto_scaling_group

    out: AutoScalingGroups = []
    for child in parent.findall(tag):
        out.append(capo_auto_scaling.types.auto_scaling_group._deserialize_query(child))
    return out
