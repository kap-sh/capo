"""Generated from Smithy shape ``com.amazonaws.ec2#GetIpamRouteOriginAuthorizationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_route_origin_authorization_info_set
    import capo_ec2.types.next_token


class GetIpamRouteOriginAuthorizationsResult(TypedDict, closed=True):
    ipam_route_origin_authorizations: NotRequired[
        "capo_ec2.types.ipam_route_origin_authorization_info_set.IpamRouteOriginAuthorizationInfoSet"
    ]
    """<p>The Route Origin Authorizations published to the RPKI.</p>"""
    next_token: NotRequired["capo_ec2.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next page of results.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> GetIpamRouteOriginAuthorizationsResult:
    out: GetIpamRouteOriginAuthorizationsResult = {}  # type: ignore[typeddict-item]
    child_ipam_route_origin_authorizations = el.find("ipamRouteOriginAuthorizationSet")
    if child_ipam_route_origin_authorizations is not None:
        import capo_ec2.types.ipam_route_origin_authorization_info_set

        out["ipam_route_origin_authorizations"] = (
            capo_ec2.types.ipam_route_origin_authorization_info_set._deserialize_ec2_query(
                child_ipam_route_origin_authorizations
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
