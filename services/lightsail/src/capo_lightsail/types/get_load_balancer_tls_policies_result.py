"""Generated from Smithy shape ``com.amazonaws.lightsail#GetLoadBalancerTlsPoliciesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.load_balancer_tls_policy_list
    import capo_lightsail.types.string


class GetLoadBalancerTlsPoliciesResult(TypedDict, closed=True):
    tls_policies: NotRequired[
        "capo_lightsail.types.load_balancer_tls_policy_list.LoadBalancerTlsPolicyList"
    ]
    """<p>An array of objects that describe the TLS security policies that are available.</p>"""
    next_page_token: NotRequired["capo_lightsail.types.string.string"]
    """<p>The token to advance to the next page of results from your request.</p> <p>A next page token is not returned if there are no more results to display.</p> <p>To get the next page of results, perform another <code>GetLoadBalancerTlsPolicies</code> request and specify the next page token using the <code>pageToken</code> parameter.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetLoadBalancerTlsPoliciesResult:
    out: GetLoadBalancerTlsPoliciesResult = {}  # type: ignore[typeddict-item]
    if data.get("tlsPolicies") is not None:
        import capo_lightsail.types.load_balancer_tls_policy_list

        out["tls_policies"] = (
            capo_lightsail.types.load_balancer_tls_policy_list._deserialize_aws_json_1_1(
                data["tlsPolicies"]
            )
        )
    if data.get("nextPageToken") is not None:
        out["next_page_token"] = data["nextPageToken"]
    return out
