"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeVpnConcentratorsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.next_token
    import capo_ec2.types.vpn_concentrator_list


class DescribeVpnConcentratorsResult(TypedDict, closed=True):
    vpn_concentrators: NotRequired[
        "capo_ec2.types.vpn_concentrator_list.VpnConcentratorList"
    ]
    """<p>Information about the VPN concentrators.</p>"""
    next_token: NotRequired["capo_ec2.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeVpnConcentratorsResult:
    out: DescribeVpnConcentratorsResult = {}  # type: ignore[typeddict-item]
    child_vpn_concentrators = el.find("vpnConcentratorSet")
    if child_vpn_concentrators is not None:
        import capo_ec2.types.vpn_concentrator_list

        out["vpn_concentrators"] = (
            capo_ec2.types.vpn_concentrator_list._deserialize_ec2_query(
                child_vpn_concentrators
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
