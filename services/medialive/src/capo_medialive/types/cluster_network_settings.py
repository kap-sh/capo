"""Generated from Smithy shape ``com.amazonaws.medialive#ClusterNetworkSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_interface_mapping
    import capo_medialive.types.__string


class ClusterNetworkSettings(TypedDict, closed=True):
    default_route: NotRequired["capo_medialive.types.__string.__string"]
    """The network interface that is the default route for traffic to and from the node. MediaLive Anywhere uses this default when the destination for the traffic isn't covered by the route table for any of the networks. Specify the value of the appropriate logicalInterfaceName parameter that you create in the interfaceMappings."""
    interface_mappings: NotRequired[
        "capo_medialive.types.__list_of_interface_mapping.__listOfInterfaceMapping"
    ]
    """An array of interfaceMapping objects for this Cluster. Each mapping logically connects one interface on the nodes with one Network. You need only one mapping for each interface because all the Nodes share the mapping."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ClusterNetworkSettings:
    out: ClusterNetworkSettings = {}  # type: ignore[typeddict-item]
    if data.get("defaultRoute") is not None:
        out["default_route"] = data["defaultRoute"]
    if data.get("interfaceMappings") is not None:
        import capo_medialive.types.__list_of_interface_mapping

        out["interface_mappings"] = (
            capo_medialive.types.__list_of_interface_mapping._deserialize_json(
                data["interfaceMappings"]
            )
        )
    return out
