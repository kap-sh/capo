"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyTrafficMirrorFilterNetworkServicesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.traffic_mirror_filter_id
    import capo_ec2.types.traffic_mirror_network_service_list


class ModifyTrafficMirrorFilterNetworkServicesRequest(TypedDict, closed=True):
    traffic_mirror_filter_id: NotRequired[
        "capo_ec2.types.traffic_mirror_filter_id.TrafficMirrorFilterId"
    ]
    """<p>The ID of the Traffic Mirror filter.</p>"""
    add_network_services: NotRequired[
        "capo_ec2.types.traffic_mirror_network_service_list.TrafficMirrorNetworkServiceList"
    ]
    """<p>The network service, for example Amazon DNS, that you want to mirror.</p>"""
    remove_network_services: NotRequired[
        "capo_ec2.types.traffic_mirror_network_service_list.TrafficMirrorNetworkServiceList"
    ]
    """<p>The network service, for example Amazon DNS, that you no longer want to mirror.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ModifyTrafficMirrorFilterNetworkServicesRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "traffic_mirror_filter_id" in value:
        pairs.append(
            (
                f"{key_prefix}TrafficMirrorFilterId",
                str(value["traffic_mirror_filter_id"]),
            )
        )
    if "add_network_services" in value:
        import capo_ec2.types.traffic_mirror_network_service_list

        capo_ec2.types.traffic_mirror_network_service_list._serialize_ec2_query(
            value["add_network_services"], pairs, f"{key_prefix}AddNetworkService"
        )
    if "remove_network_services" in value:
        import capo_ec2.types.traffic_mirror_network_service_list

        capo_ec2.types.traffic_mirror_network_service_list._serialize_ec2_query(
            value["remove_network_services"], pairs, f"{key_prefix}RemoveNetworkService"
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
