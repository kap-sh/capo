"""Generated from Smithy shape ``com.amazonaws.redshift#GetReservedNodeExchangeConfigurationOptionsOutputMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.reserved_node_configuration_option_list
    import capo_redshift.types.string


class GetReservedNodeExchangeConfigurationOptionsOutputMessage(TypedDict, closed=True):
    marker: NotRequired["capo_redshift.types.string.String"]
    """<p>A pagination token provided by a previous <code>GetReservedNodeExchangeConfigurationOptions</code> request.</p>"""
    reserved_node_configuration_option_list: NotRequired[
        "capo_redshift.types.reserved_node_configuration_option_list.ReservedNodeConfigurationOptionList"
    ]
    """<p>the configuration options for the reserved-node exchange. These options include information about the source reserved node and target reserved node. Details include the node type, the price, the node count, and the offering type.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(
    el: Element,
) -> GetReservedNodeExchangeConfigurationOptionsOutputMessage:
    out: GetReservedNodeExchangeConfigurationOptionsOutputMessage = {}  # type: ignore[typeddict-item]
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    child_reserved_node_configuration_option_list = el.find(
        "ReservedNodeConfigurationOptionList"
    )
    if child_reserved_node_configuration_option_list is not None:
        import capo_redshift.types.reserved_node_configuration_option_list

        out["reserved_node_configuration_option_list"] = (
            capo_redshift.types.reserved_node_configuration_option_list._deserialize_query(
                child_reserved_node_configuration_option_list
            )
        )
    return out
