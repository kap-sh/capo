"""Generated from Smithy shape ``com.amazonaws.route53#SubnetConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.subnet_configuration

SubnetConfigurationList: TypeAlias = list[
    "capo_route_53.types.subnet_configuration.SubnetConfiguration"
]


# --- restXml ser/de ---
def _serialize_xml(value: SubnetConfigurationList, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    for item in value:
        import capo_route_53.types.subnet_configuration

        capo_route_53.types.subnet_configuration._serialize_xml(
            item, el, "SubnetConfiguration"
        )


def _deserialize_xml(el: Element) -> SubnetConfigurationList:
    import capo_route_53.types.subnet_configuration

    out: SubnetConfigurationList = []
    for child in el.findall("SubnetConfiguration"):
        out.append(capo_route_53.types.subnet_configuration._deserialize_xml(child))
    return out


def _serialize_xml_flat(
    value: SubnetConfigurationList, parent: Element, tag: str
) -> None:
    """Variant for parents with ``@xmlFlattened`` on the referencing member. Items go directly under ``parent``."""
    for item in value:
        import capo_route_53.types.subnet_configuration

        capo_route_53.types.subnet_configuration._serialize_xml(item, parent, tag)


def _deserialize_xml_flat(parent: Element, tag: str) -> SubnetConfigurationList:
    import capo_route_53.types.subnet_configuration

    out: SubnetConfigurationList = []
    for child in parent.findall(tag):
        out.append(capo_route_53.types.subnet_configuration._deserialize_xml(child))
    return out
