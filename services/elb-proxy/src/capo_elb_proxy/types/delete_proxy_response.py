"""Generated from Smithy shape ``com.amazonaws.elbproxy#DeleteProxyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.amazon_resource_name
    import capo_elb_proxy.types.proxy_name
    import capo_elb_proxy.types.proxy_status


class DeleteProxyResponse(TypedDict, closed=True):
    arn: "capo_elb_proxy.types.amazon_resource_name.AmazonResourceName"
    """The Amazon Resource Name (ARN) of the proxy."""
    name: "capo_elb_proxy.types.proxy_name.ProxyName"
    """The name of the proxy."""
    status: NotRequired["capo_elb_proxy.types.proxy_status.ProxyStatus"]
    """The status of the proxy."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteProxyResponse) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    out["name"] = value["name"]
    if "status" in value:
        import capo_elb_proxy.types.proxy_status

        out["status"] = capo_elb_proxy.types.proxy_status.serialize_cbor(
            value["status"]
        )
    return out


def deserialize_cbor(data: dict) -> DeleteProxyResponse:
    out: DeleteProxyResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("status") is not None:
        import capo_elb_proxy.types.proxy_status

        out["status"] = capo_elb_proxy.types.proxy_status.deserialize_cbor(
            data["status"]
        )
    return out
