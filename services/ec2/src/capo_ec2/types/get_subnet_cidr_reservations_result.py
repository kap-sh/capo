"""Generated from Smithy shape ``com.amazonaws.ec2#GetSubnetCidrReservationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.subnet_cidr_reservation_list


class GetSubnetCidrReservationsResult(TypedDict, closed=True):
    subnet_ipv4_cidr_reservations: NotRequired[
        "capo_ec2.types.subnet_cidr_reservation_list.SubnetCidrReservationList"
    ]
    """<p>Information about the IPv4 subnet CIDR reservations.</p>"""
    subnet_ipv6_cidr_reservations: NotRequired[
        "capo_ec2.types.subnet_cidr_reservation_list.SubnetCidrReservationList"
    ]
    """<p>Information about the IPv6 subnet CIDR reservations.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> GetSubnetCidrReservationsResult:
    out: GetSubnetCidrReservationsResult = {}  # type: ignore[typeddict-item]
    child_subnet_ipv4_cidr_reservations = el.find("subnetIpv4CidrReservationSet")
    if child_subnet_ipv4_cidr_reservations is not None:
        import capo_ec2.types.subnet_cidr_reservation_list

        out["subnet_ipv4_cidr_reservations"] = (
            capo_ec2.types.subnet_cidr_reservation_list._deserialize_ec2_query(
                child_subnet_ipv4_cidr_reservations
            )
        )
    child_subnet_ipv6_cidr_reservations = el.find("subnetIpv6CidrReservationSet")
    if child_subnet_ipv6_cidr_reservations is not None:
        import capo_ec2.types.subnet_cidr_reservation_list

        out["subnet_ipv6_cidr_reservations"] = (
            capo_ec2.types.subnet_cidr_reservation_list._deserialize_ec2_query(
                child_subnet_ipv6_cidr_reservations
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
