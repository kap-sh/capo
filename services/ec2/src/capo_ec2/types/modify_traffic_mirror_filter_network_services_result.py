"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyTrafficMirrorFilterNetworkServicesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.traffic_mirror_filter


class ModifyTrafficMirrorFilterNetworkServicesResult(TypedDict, closed=True):
    traffic_mirror_filter: NotRequired[
        "capo_ec2.types.traffic_mirror_filter.TrafficMirrorFilter"
    ]
    """<p>The Traffic Mirror filter that the network service is associated with.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> ModifyTrafficMirrorFilterNetworkServicesResult:
    out: ModifyTrafficMirrorFilterNetworkServicesResult = {}  # type: ignore[typeddict-item]
    child_traffic_mirror_filter = el.find("trafficMirrorFilter")
    if child_traffic_mirror_filter is not None:
        import capo_ec2.types.traffic_mirror_filter

        out["traffic_mirror_filter"] = (
            capo_ec2.types.traffic_mirror_filter._deserialize_ec2_query(
                child_traffic_mirror_filter
            )
        )
    return out
