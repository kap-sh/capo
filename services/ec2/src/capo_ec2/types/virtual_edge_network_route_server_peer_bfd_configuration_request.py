"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkRouteServerPeerBfdConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boxed_integer


class VirtualEdgeNetworkRouteServerPeerBfdConfigurationRequest(TypedDict, closed=True):
    duration: NotRequired["capo_ec2.types.boxed_integer.BoxedInteger"]
    """<p>The minimum interval, in milliseconds, between BFD control packets. Valid values are from 100 to 30000. The default is 100.</p>"""
    multiplier: NotRequired["capo_ec2.types.boxed_integer.BoxedInteger"]
    """<p>The number of consecutive BFD control packets that can be missed before the peer is considered unavailable. Valid values are from 3 to 10. The default is 3.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: VirtualEdgeNetworkRouteServerPeerBfdConfigurationRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "duration" in value:
        pairs.append((f"{key_prefix}Duration", str(value["duration"])))
    if "multiplier" in value:
        pairs.append((f"{key_prefix}Multiplier", str(value["multiplier"])))


def deserialize_ec2_query(
    el: Element,
) -> VirtualEdgeNetworkRouteServerPeerBfdConfigurationRequest:
    out: VirtualEdgeNetworkRouteServerPeerBfdConfigurationRequest = {}  # type: ignore[typeddict-item]
    child_duration = el.find("Duration")
    if child_duration is not None:
        out["duration"] = int(child_duration.text or "")
    child_multiplier = el.find("Multiplier")
    if child_multiplier is not None:
        out["multiplier"] = int(child_multiplier.text or "")
    return out
