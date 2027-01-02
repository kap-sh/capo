"""Generated from Smithy shape ``com.amazonaws.redshift#NodeConfigurationOptionList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.node_configuration_option

NodeConfigurationOptionList: TypeAlias = list[
    "capo_redshift.types.node_configuration_option.NodeConfigurationOption"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> NodeConfigurationOptionList:
    import capo_redshift.types.node_configuration_option

    out: NodeConfigurationOptionList = []
    for child in el.findall("NodeConfigurationOption"):
        out.append(
            capo_redshift.types.node_configuration_option._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> NodeConfigurationOptionList:
    import capo_redshift.types.node_configuration_option

    out: NodeConfigurationOptionList = []
    for child in parent.findall(tag):
        out.append(
            capo_redshift.types.node_configuration_option._deserialize_query(child)
        )
    return out
