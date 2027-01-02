"""Generated from Smithy shape ``com.amazonaws.redshift#ReservedNodeConfigurationOptionList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.reserved_node_configuration_option

ReservedNodeConfigurationOptionList: TypeAlias = list[
    "capo_redshift.types.reserved_node_configuration_option.ReservedNodeConfigurationOption"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ReservedNodeConfigurationOptionList:
    import capo_redshift.types.reserved_node_configuration_option

    out: ReservedNodeConfigurationOptionList = []
    for child in el.findall("ReservedNodeConfigurationOption"):
        out.append(
            capo_redshift.types.reserved_node_configuration_option._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> ReservedNodeConfigurationOptionList:
    import capo_redshift.types.reserved_node_configuration_option

    out: ReservedNodeConfigurationOptionList = []
    for child in parent.findall(tag):
        out.append(
            capo_redshift.types.reserved_node_configuration_option._deserialize_query(
                child
            )
        )
    return out
