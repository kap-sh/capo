"""Generated from Smithy shape ``com.amazonaws.directconnect#VirtualInterfaceTestHistory``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_direct_connect.types.bgp_peer_id_list
    import capo_direct_connect.types.end_time
    import capo_direct_connect.types.failure_test_history_status
    import capo_direct_connect.types.owner_account
    import capo_direct_connect.types.start_time
    import capo_direct_connect.types.test_duration
    import capo_direct_connect.types.test_id
    import capo_direct_connect.types.virtual_interface_id


class VirtualInterfaceTestHistory(TypedDict, closed=True):
    test_id: NotRequired["capo_direct_connect.types.test_id.TestId"]
    """<p>The ID of the virtual interface failover test.</p>"""
    virtual_interface_id: NotRequired[
        "capo_direct_connect.types.virtual_interface_id.VirtualInterfaceId"
    ]
    """<p>The ID of the tested virtual interface.</p>"""
    bgp_peers: NotRequired["capo_direct_connect.types.bgp_peer_id_list.BGPPeerIdList"]
    """<p>The BGP peers that were put in the DOWN state as part of the virtual interface failover test.</p>"""
    status: NotRequired[
        "capo_direct_connect.types.failure_test_history_status.FailureTestHistoryStatus"
    ]
    """<p>The status of the virtual interface failover test.</p>"""
    owner_account: NotRequired["capo_direct_connect.types.owner_account.OwnerAccount"]
    """<p>The owner ID of the tested virtual interface.</p>"""
    test_duration_in_minutes: NotRequired[
        "capo_direct_connect.types.test_duration.TestDuration"
    ]
    """<p>The time that the virtual interface failover test ran in minutes.</p>"""
    start_time: NotRequired["capo_direct_connect.types.start_time.StartTime"]
    """<p>The time that the virtual interface moves to the DOWN state.</p>"""
    end_time: NotRequired["capo_direct_connect.types.end_time.EndTime"]
    """<p>The time that the virtual interface moves out of the DOWN state.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> VirtualInterfaceTestHistory:
    out: VirtualInterfaceTestHistory = {}  # type: ignore[typeddict-item]
    if data.get("testId") is not None:
        out["test_id"] = data["testId"]
    if data.get("virtualInterfaceId") is not None:
        out["virtual_interface_id"] = data["virtualInterfaceId"]
    if data.get("bgpPeers") is not None:
        import capo_direct_connect.types.bgp_peer_id_list

        out["bgp_peers"] = (
            capo_direct_connect.types.bgp_peer_id_list._deserialize_aws_json_1_1(
                data["bgpPeers"]
            )
        )
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("ownerAccount") is not None:
        out["owner_account"] = data["ownerAccount"]
    if data.get("testDurationInMinutes") is not None:
        out["test_duration_in_minutes"] = data["testDurationInMinutes"]
    if data.get("startTime") is not None:
        import capo_direct_connect.types.start_time

        out["start_time"] = (
            capo_direct_connect.types.start_time._deserialize_aws_json_1_1(
                data["startTime"]
            )
        )
    if data.get("endTime") is not None:
        import capo_direct_connect.types.end_time

        out["end_time"] = capo_direct_connect.types.end_time._deserialize_aws_json_1_1(
            data["endTime"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> VirtualInterfaceTestHistory:
    out: VirtualInterfaceTestHistory = {}  # type: ignore[typeddict-item]
    if data.get("testId") is not None:
        out["test_id"] = data["testId"]
    if data.get("virtualInterfaceId") is not None:
        out["virtual_interface_id"] = data["virtualInterfaceId"]
    if data.get("bgpPeers") is not None:
        import capo_direct_connect.types.bgp_peer_id_list

        out["bgp_peers"] = capo_direct_connect.types.bgp_peer_id_list._deserialize_cbor(
            data["bgpPeers"]
        )
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("ownerAccount") is not None:
        out["owner_account"] = data["ownerAccount"]
    if data.get("testDurationInMinutes") is not None:
        out["test_duration_in_minutes"] = data["testDurationInMinutes"]
    if data.get("startTime") is not None:
        import capo_direct_connect.types.start_time

        out["start_time"] = capo_direct_connect.types.start_time._deserialize_cbor(
            data["startTime"]
        )
    if data.get("endTime") is not None:
        import capo_direct_connect.types.end_time

        out["end_time"] = capo_direct_connect.types.end_time._deserialize_cbor(
            data["endTime"]
        )
    return out
