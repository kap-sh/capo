"""Generated from Smithy shape ``com.amazonaws.elbproxy#ProxySummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_elb_proxy.types.amazon_resource_name
    import capo_elb_proxy.types.proxy_name
    import capo_elb_proxy.types.proxy_status
    import capo_elb_proxy.types.proxy_type


class ProxySummary(TypedDict, closed=True):
    arn: NotRequired["capo_elb_proxy.types.amazon_resource_name.AmazonResourceName"]
    """The Amazon Resource Name (ARN) of the proxy."""
    name: NotRequired["capo_elb_proxy.types.proxy_name.ProxyName"]
    """The name of the proxy."""
    type: NotRequired["capo_elb_proxy.types.proxy_type.ProxyType"]
    """The type of proxy."""
    dns_name: NotRequired["str"]
    """The DNS name of the proxy."""
    vpc_id: NotRequired["str"]
    """The ID of the VPC."""
    status: NotRequired["capo_elb_proxy.types.proxy_status.ProxyStatus"]
    """The status of the proxy."""
    created_at: NotRequired["datetime.datetime"]
    """The date and time that the proxy was created."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ProxySummary) -> dict:
    out: dict = {}
    if "arn" in value:
        out["arn"] = value["arn"]
    if "name" in value:
        out["name"] = value["name"]
    if "type" in value:
        import capo_elb_proxy.types.proxy_type

        out["type"] = capo_elb_proxy.types.proxy_type.serialize_cbor(value["type"])
    if "dns_name" in value:
        out["dnsName"] = value["dns_name"]
    if "vpc_id" in value:
        out["vpcId"] = value["vpc_id"]
    if "status" in value:
        import capo_elb_proxy.types.proxy_status

        out["status"] = capo_elb_proxy.types.proxy_status.serialize_cbor(
            value["status"]
        )
    if "created_at" in value:
        import capo_elb_proxy.types._prelude.timestamp

        out["createdAt"] = capo_elb_proxy.types._prelude.timestamp.serialize_cbor(
            value["created_at"]
        )
    return out


def deserialize_cbor(data: dict) -> ProxySummary:
    out: ProxySummary = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("type") is not None:
        import capo_elb_proxy.types.proxy_type

        out["type"] = capo_elb_proxy.types.proxy_type.deserialize_cbor(data["type"])
    if data.get("dnsName") is not None:
        out["dns_name"] = data["dnsName"]
    if data.get("vpcId") is not None:
        out["vpc_id"] = data["vpcId"]
    if data.get("status") is not None:
        import capo_elb_proxy.types.proxy_status

        out["status"] = capo_elb_proxy.types.proxy_status.deserialize_cbor(
            data["status"]
        )
    if data.get("createdAt") is not None:
        import capo_elb_proxy.types._prelude.timestamp

        out["created_at"] = capo_elb_proxy.types._prelude.timestamp.deserialize_cbor(
            data["createdAt"]
        )
    return out
