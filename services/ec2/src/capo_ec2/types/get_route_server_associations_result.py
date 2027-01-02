"""Generated from Smithy shape ``com.amazonaws.ec2#GetRouteServerAssociationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.route_server_associations_list


class GetRouteServerAssociationsResult(TypedDict, closed=True):
    route_server_associations: NotRequired[
        "capo_ec2.types.route_server_associations_list.RouteServerAssociationsList"
    ]
    """<p>Information about the associations for the specified route server.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> GetRouteServerAssociationsResult:
    out: GetRouteServerAssociationsResult = {}  # type: ignore[typeddict-item]
    child_route_server_associations = el.find("routeServerAssociationSet")
    if child_route_server_associations is not None:
        import capo_ec2.types.route_server_associations_list

        out["route_server_associations"] = (
            capo_ec2.types.route_server_associations_list._deserialize_ec2_query(
                child_route_server_associations
            )
        )
    return out
