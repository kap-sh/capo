"""Generated from Smithy shape ``com.amazonaws.ec2#GetVpnConnectionDeviceTypesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.next_token
    import capo_ec2.types.vpn_connection_device_type_list


class GetVpnConnectionDeviceTypesResult(TypedDict, closed=True):
    vpn_connection_device_types: NotRequired[
        "capo_ec2.types.vpn_connection_device_type_list.VpnConnectionDeviceTypeList"
    ]
    """<p>List of customer gateway devices that have a sample configuration file available for use.</p>"""
    next_token: NotRequired["capo_ec2.types.next_token.NextToken"]
    """<p>The <code>NextToken</code> value to include in a future <code>GetVpnConnectionDeviceTypes</code> request. When the results of a <code>GetVpnConnectionDeviceTypes</code> request exceed <code>MaxResults</code>, this value can be used to retrieve the next page of results. This value is null when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> GetVpnConnectionDeviceTypesResult:
    out: GetVpnConnectionDeviceTypesResult = {}  # type: ignore[typeddict-item]
    child_vpn_connection_device_types = el.find("vpnConnectionDeviceTypeSet")
    if child_vpn_connection_device_types is not None:
        import capo_ec2.types.vpn_connection_device_type_list

        out["vpn_connection_device_types"] = (
            capo_ec2.types.vpn_connection_device_type_list._deserialize_ec2_query(
                child_vpn_connection_device_types
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
