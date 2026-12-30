"""Generated from Smithy shape ``com.amazonaws.autoscaling#LaunchConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.launch_configuration

LaunchConfigurations: TypeAlias = list[
    "capo_auto_scaling.types.launch_configuration.LaunchConfiguration"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> LaunchConfigurations:
    import capo_auto_scaling.types.launch_configuration

    out: LaunchConfigurations = []
    for child in el.findall("member"):
        out.append(
            capo_auto_scaling.types.launch_configuration.deserialize_query(child)
        )
    return out


def deserialize_query_flat(parent: Element, tag: str) -> LaunchConfigurations:
    import capo_auto_scaling.types.launch_configuration

    out: LaunchConfigurations = []
    for child in parent.findall(tag):
        out.append(
            capo_auto_scaling.types.launch_configuration.deserialize_query(child)
        )
    return out
