"""Generated from Smithy shape ``com.amazonaws.cloudfront#CreateConnectionGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.boolean
    import capo_cloudfront.types.string
    import capo_cloudfront.types.tags
    import capo_cloudfront.types.viewer_fallback


class CreateConnectionGroupRequest(TypedDict, closed=True):
    name: "capo_cloudfront.types.string.string"
    """<p>The name of the connection group. Enter a friendly identifier that is unique within your Amazon Web Services account. This name can't be updated after you create the connection group.</p>"""
    ipv6_enabled: NotRequired["capo_cloudfront.types.boolean.boolean"]
    """<p>Enable IPv6 for the connection group. The default is <code>true</code>. For more information, see <a href="https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-web-values-specify.html#DownloadDistValuesEnableIPv6">Enable IPv6</a> in the <i>Amazon CloudFront Developer Guide</i>.</p>"""
    tags: NotRequired["capo_cloudfront.types.tags.Tags"]
    anycast_ip_list_id: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The ID of the Anycast static IP list.</p>"""
    enabled: NotRequired["capo_cloudfront.types.boolean.boolean"]
    """<p>Enable the connection group.</p>"""
    viewer_fallback: NotRequired["capo_cloudfront.types.viewer_fallback.ViewerFallback"]
    """<p>The distribution whose certificate CloudFront uses for viewer requests that arrive on the connection group's Anycast static IPs without Server Name Indication (SNI).</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: CreateConnectionGroupRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    SubElement(el, "Name").text = str(value["name"])
    if "ipv6_enabled" in value:
        SubElement(el, "Ipv6Enabled").text = (
            "true" if value["ipv6_enabled"] else "false"
        )
    if "tags" in value:
        import capo_cloudfront.types.tags

        capo_cloudfront.types.tags._serialize_xml(value["tags"], el, "Tags")
    if "anycast_ip_list_id" in value:
        SubElement(el, "AnycastIpListId").text = str(value["anycast_ip_list_id"])
    if "enabled" in value:
        SubElement(el, "Enabled").text = "true" if value["enabled"] else "false"
    if "viewer_fallback" in value:
        import capo_cloudfront.types.viewer_fallback

        capo_cloudfront.types.viewer_fallback._serialize_xml(
            value["viewer_fallback"], el, "ViewerFallback"
        )
