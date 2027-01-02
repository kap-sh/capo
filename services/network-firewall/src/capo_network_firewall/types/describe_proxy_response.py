"""Generated from Smithy shape ``com.amazonaws.networkfirewall#DescribeProxyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_network_firewall.types.describe_proxy_resource
    import capo_network_firewall.types.update_token


class DescribeProxyResponse(TypedDict, closed=True):
    proxy: NotRequired[
        "capo_network_firewall.types.describe_proxy_resource.DescribeProxyResource"
    ]
    """<p>Proxy attached to a NAT gateway. </p>"""
    update_token: NotRequired["capo_network_firewall.types.update_token.UpdateToken"]
    """<p>A token used for optimistic locking. Network Firewall returns a token to your requests that access the proxy. The token marks the state of the proxy resource at the time of the request. </p> <p>To make changes to the proxy, you provide the token in your request. Network Firewall uses the token to ensure that the proxy hasn't changed since you last retrieved it. If it has changed, the operation fails with an <code>InvalidTokenException</code>. If this happens, retrieve the proxy again to get a current copy of it with a current token. Reapply your changes as needed, then try the operation again using the new token. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeProxyResponse:
    out: DescribeProxyResponse = {}  # type: ignore[typeddict-item]
    if data.get("Proxy") is not None:
        import capo_network_firewall.types.describe_proxy_resource

        out["proxy"] = (
            capo_network_firewall.types.describe_proxy_resource._deserialize_aws_json_1_0(
                data["Proxy"]
            )
        )
    if data.get("UpdateToken") is not None:
        out["update_token"] = data["UpdateToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeProxyResponse:
    out: DescribeProxyResponse = {}  # type: ignore[typeddict-item]
    if data.get("Proxy") is not None:
        import capo_network_firewall.types.describe_proxy_resource

        out["proxy"] = (
            capo_network_firewall.types.describe_proxy_resource._deserialize_cbor(
                data["Proxy"]
            )
        )
    if data.get("UpdateToken") is not None:
        out["update_token"] = data["UpdateToken"]
    return out
