"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEc2InstanceMetadataOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.integer
    import capo_securityhub.types.non_empty_string


class AwsEc2InstanceMetadataOptions(TypedDict, closed=True):
    http_endpoint: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>Enables or disables the HTTP metadata endpoint on the instance. </p>"""
    http_protocol_ipv6: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>Enables or disables the IPv6 endpoint for the instance metadata service. </p>"""
    http_put_response_hop_limit: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The desired HTTP PUT response hop limit for instance metadata requests. The larger the number, the further instance metadata requests can travel. </p>"""
    http_tokens: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The state of token usage for your instance metadata requests. </p>"""
    instance_metadata_tags: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>Specifies whether to allow access to instance tags from the instance metadata. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEc2InstanceMetadataOptions) -> dict:
    out: dict = {}
    if "http_endpoint" in value:
        out["HttpEndpoint"] = value["http_endpoint"]
    if "http_protocol_ipv6" in value:
        out["HttpProtocolIpv6"] = value["http_protocol_ipv6"]
    if "http_put_response_hop_limit" in value:
        out["HttpPutResponseHopLimit"] = value["http_put_response_hop_limit"]
    if "http_tokens" in value:
        out["HttpTokens"] = value["http_tokens"]
    if "instance_metadata_tags" in value:
        out["InstanceMetadataTags"] = value["instance_metadata_tags"]
    return out


def _deserialize_json(data: dict) -> AwsEc2InstanceMetadataOptions:
    out: AwsEc2InstanceMetadataOptions = {}  # type: ignore[typeddict-item]
    if data.get("HttpEndpoint") is not None:
        out["http_endpoint"] = data["HttpEndpoint"]
    if data.get("HttpProtocolIpv6") is not None:
        out["http_protocol_ipv6"] = data["HttpProtocolIpv6"]
    if data.get("HttpPutResponseHopLimit") is not None:
        out["http_put_response_hop_limit"] = data["HttpPutResponseHopLimit"]
    if data.get("HttpTokens") is not None:
        out["http_tokens"] = data["HttpTokens"]
    if data.get("InstanceMetadataTags") is not None:
        out["instance_metadata_tags"] = data["InstanceMetadataTags"]
    return out
