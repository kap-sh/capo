"""Generated from Smithy shape ``com.amazonaws.route53domains#GetContactReachabilityStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route_53_domains.types.domain_name
    import capo_route_53_domains.types.reachability_status


class GetContactReachabilityStatusResponse(TypedDict, closed=True):
    domain_name: NotRequired["capo_route_53_domains.types.domain_name.DomainName"]
    """<p>The domain name for which you requested the reachability status.</p>"""
    status: NotRequired[
        "capo_route_53_domains.types.reachability_status.ReachabilityStatus"
    ]
    """<p>Whether the registrant contact has responded. Values include the following:</p> <dl> <dt>PENDING</dt> <dd> <p>We sent the confirmation email and haven't received a response yet.</p> </dd> <dt>DONE</dt> <dd> <p>We sent the email and got confirmation from the registrant contact.</p> </dd> <dt>EXPIRED</dt> <dd> <p>The time limit expired before the registrant contact responded.</p> </dd> </dl>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetContactReachabilityStatusResponse:
    out: GetContactReachabilityStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("domainName") is not None:
        out["domain_name"] = data["domainName"]
    if data.get("status") is not None:
        import capo_route_53_domains.types.reachability_status

        out["status"] = (
            capo_route_53_domains.types.reachability_status._deserialize_aws_json_1_1(
                data["status"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> GetContactReachabilityStatusResponse:
    out: GetContactReachabilityStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("domainName") is not None:
        out["domain_name"] = data["domainName"]
    if data.get("status") is not None:
        import capo_route_53_domains.types.reachability_status

        out["status"] = (
            capo_route_53_domains.types.reachability_status._deserialize_cbor(
                data["status"]
            )
        )
    return out
