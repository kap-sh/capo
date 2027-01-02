"""Generated from Smithy shape ``com.amazonaws.lightsail#GetLoadBalancersResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.load_balancer_list
    import capo_lightsail.types.string


class GetLoadBalancersResult(TypedDict, closed=True):
    load_balancers: NotRequired[
        "capo_lightsail.types.load_balancer_list.LoadBalancerList"
    ]
    """<p>An array of LoadBalancer objects describing your load balancers.</p>"""
    next_page_token: NotRequired["capo_lightsail.types.string.string"]
    """<p>The token to advance to the next page of results from your request.</p> <p>A next page token is not returned if there are no more results to display.</p> <p>To get the next page of results, perform another <code>GetLoadBalancers</code> request and specify the next page token using the <code>pageToken</code> parameter.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetLoadBalancersResult:
    out: GetLoadBalancersResult = {}  # type: ignore[typeddict-item]
    if data.get("loadBalancers") is not None:
        import capo_lightsail.types.load_balancer_list

        out["load_balancers"] = (
            capo_lightsail.types.load_balancer_list._deserialize_aws_json_1_1(
                data["loadBalancers"]
            )
        )
    if data.get("nextPageToken") is not None:
        out["next_page_token"] = data["nextPageToken"]
    return out
