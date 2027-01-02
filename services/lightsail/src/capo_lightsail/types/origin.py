"""Generated from Smithy shape ``com.amazonaws.lightsail#Origin``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.boolean
    import capo_lightsail.types.integer
    import capo_lightsail.types.origin_ip_address_type_enum
    import capo_lightsail.types.origin_protocol_policy_enum
    import capo_lightsail.types.region_name
    import capo_lightsail.types.resource_name
    import capo_lightsail.types.resource_type


class Origin(TypedDict, closed=True):
    name: NotRequired["capo_lightsail.types.resource_name.ResourceName"]
    """<p>The name of the origin resource.</p>"""
    resource_type: NotRequired["capo_lightsail.types.resource_type.ResourceType"]
    """<p>The resource type of the origin resource (<i>Instance</i>).</p>"""
    region_name: NotRequired["capo_lightsail.types.region_name.RegionName"]
    """<p>The AWS Region name of the origin resource.</p>"""
    protocol_policy: NotRequired[
        "capo_lightsail.types.origin_protocol_policy_enum.OriginProtocolPolicyEnum"
    ]
    """<p>The protocol that your Amazon Lightsail distribution uses when establishing a connection with your origin to pull content.</p>"""
    response_timeout: NotRequired["capo_lightsail.types.integer.integer"]
    """<p>The amount of time, in seconds, that the distribution waits for a response after forwarding a request to the origin. The minimum timeout is 1 second, the maximum is 60 seconds, and the default (if you don't specify otherwise) is 30 seconds.</p>"""
    ip_address_type: NotRequired[
        "capo_lightsail.types.origin_ip_address_type_enum.OriginIpAddressTypeEnum"
    ]
    """<p>The IP address type that the distribution uses when connecting to the origin.</p> <p>The possible values are <code>ipv4</code> for IPv4 only, <code>ipv6</code> for IPv6 only, and <code>dualstack</code> for IPv4 and IPv6.</p>"""
    is_private_origin_access_enabled: NotRequired[
        "capo_lightsail.types.boolean.boolean"
    ]
    """<p>Specifies whether private origin access is enabled for the distribution's origin. With private origin access, the distribution can serve objects that aren't publicly accessible from a Lightsail bucket.</p> <p>This applies when you set the bucket's <code>getObject</code> access rule to <code>private</code>. It also applies when you set <code>getObject</code> to <code>public</code> but set individual objects to private.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Origin:
    out: Origin = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("resourceType") is not None:
        import capo_lightsail.types.resource_type

        out["resource_type"] = (
            capo_lightsail.types.resource_type._deserialize_aws_json_1_1(
                data["resourceType"]
            )
        )
    if data.get("regionName") is not None:
        import capo_lightsail.types.region_name

        out["region_name"] = capo_lightsail.types.region_name._deserialize_aws_json_1_1(
            data["regionName"]
        )
    if data.get("protocolPolicy") is not None:
        import capo_lightsail.types.origin_protocol_policy_enum

        out["protocol_policy"] = (
            capo_lightsail.types.origin_protocol_policy_enum._deserialize_aws_json_1_1(
                data["protocolPolicy"]
            )
        )
    if data.get("responseTimeout") is not None:
        out["response_timeout"] = data["responseTimeout"]
    if data.get("ipAddressType") is not None:
        import capo_lightsail.types.origin_ip_address_type_enum

        out["ip_address_type"] = (
            capo_lightsail.types.origin_ip_address_type_enum._deserialize_aws_json_1_1(
                data["ipAddressType"]
            )
        )
    if data.get("isPrivateOriginAccessEnabled") is not None:
        out["is_private_origin_access_enabled"] = data["isPrivateOriginAccessEnabled"]
    return out
