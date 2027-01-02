"""Generated from Smithy shape ``com.amazonaws.cloudfront#ConnectionGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.boolean
    import capo_cloudfront.types.string
    import capo_cloudfront.types.tags
    import capo_cloudfront.types.timestamp
    import capo_cloudfront.types.viewer_fallback


class ConnectionGroup(TypedDict, closed=True):
    id: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The ID of the connection group.</p>"""
    name: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The name of the connection group.</p>"""
    arn: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The Amazon Resource Name (ARN) of the connection group.</p>"""
    created_time: NotRequired["capo_cloudfront.types.timestamp.timestamp"]
    """<p>The date and time when the connection group was created.</p>"""
    last_modified_time: NotRequired["capo_cloudfront.types.timestamp.timestamp"]
    """<p>The date and time when the connection group was updated.</p>"""
    tags: NotRequired["capo_cloudfront.types.tags.Tags"]
    ipv6_enabled: NotRequired["capo_cloudfront.types.boolean.boolean"]
    """<p>IPv6 is enabled for the connection group.</p>"""
    routing_endpoint: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The routing endpoint (also known as the DNS name) that is assigned to the connection group, such as d111111abcdef8.cloudfront.net.</p>"""
    anycast_ip_list_id: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The ID of the Anycast static IP list.</p>"""
    status: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The status of the connection group.</p>"""
    enabled: NotRequired["capo_cloudfront.types.boolean.boolean"]
    """<p>Whether the connection group is enabled.</p>"""
    is_default: NotRequired["capo_cloudfront.types.boolean.boolean"]
    """<p>Whether the connection group is the default connection group for the distribution tenants.</p>"""
    viewer_fallback: NotRequired["capo_cloudfront.types.viewer_fallback.ViewerFallback"]
    """<p>The distribution whose certificate CloudFront uses for viewer requests that arrive on the connection group's Anycast static IPs without Server Name Indication (SNI).</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ConnectionGroup:
    out: ConnectionGroup = {}  # type: ignore[typeddict-item]
    child_id = el.find("Id")
    if child_id is not None:
        out["id"] = str(child_id.text or "")
    child_name = el.find("Name")
    if child_name is not None:
        out["name"] = str(child_name.text or "")
    child_arn = el.find("Arn")
    if child_arn is not None:
        out["arn"] = str(child_arn.text or "")
    child_created_time = el.find("CreatedTime")
    if child_created_time is not None:
        import capo_cloudfront.types.timestamp

        out["created_time"] = capo_cloudfront.types.timestamp._deserialize_xml(
            child_created_time
        )
    child_last_modified_time = el.find("LastModifiedTime")
    if child_last_modified_time is not None:
        import capo_cloudfront.types.timestamp

        out["last_modified_time"] = capo_cloudfront.types.timestamp._deserialize_xml(
            child_last_modified_time
        )
    child_tags = el.find("Tags")
    if child_tags is not None:
        import capo_cloudfront.types.tags

        out["tags"] = capo_cloudfront.types.tags._deserialize_xml(child_tags)
    child_ipv6_enabled = el.find("Ipv6Enabled")
    if child_ipv6_enabled is not None:
        out["ipv6_enabled"] = (child_ipv6_enabled.text or "").lower() == "true"
    child_routing_endpoint = el.find("RoutingEndpoint")
    if child_routing_endpoint is not None:
        out["routing_endpoint"] = str(child_routing_endpoint.text or "")
    child_anycast_ip_list_id = el.find("AnycastIpListId")
    if child_anycast_ip_list_id is not None:
        out["anycast_ip_list_id"] = str(child_anycast_ip_list_id.text or "")
    child_status = el.find("Status")
    if child_status is not None:
        out["status"] = str(child_status.text or "")
    child_enabled = el.find("Enabled")
    if child_enabled is not None:
        out["enabled"] = (child_enabled.text or "").lower() == "true"
    child_is_default = el.find("IsDefault")
    if child_is_default is not None:
        out["is_default"] = (child_is_default.text or "").lower() == "true"
    child_viewer_fallback = el.find("ViewerFallback")
    if child_viewer_fallback is not None:
        import capo_cloudfront.types.viewer_fallback

        out["viewer_fallback"] = capo_cloudfront.types.viewer_fallback._deserialize_xml(
            child_viewer_fallback
        )
    return out
