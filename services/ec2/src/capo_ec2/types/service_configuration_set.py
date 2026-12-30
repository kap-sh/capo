"""Generated from Smithy shape ``com.amazonaws.ec2#ServiceConfigurationSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.service_configuration

ServiceConfigurationSet: TypeAlias = list[
    "capo_ec2.types.service_configuration.ServiceConfiguration"
]


# --- ec2Query ser/de ---
def deserialize_ec2_query(el: Element) -> ServiceConfigurationSet:
    import capo_ec2.types.service_configuration

    out: ServiceConfigurationSet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.service_configuration.deserialize_ec2_query(child))
    return out


def deserialize_ec2_query_flat(parent: Element, tag: str) -> ServiceConfigurationSet:
    import capo_ec2.types.service_configuration

    out: ServiceConfigurationSet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.service_configuration.deserialize_ec2_query(child))
    return out
