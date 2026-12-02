"""Generated from Smithy shape ``com.amazonaws.cloudfront#VpcOriginConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.integer
    import capo_cloudfront.types.origin_http_version
    import capo_cloudfront.types.string


class VpcOriginConfig(TypedDict, closed=True):
    vpc_origin_id: "capo_cloudfront.types.string.string"
    """<p>The VPC origin ID.</p>"""
    owner_account_id: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The account ID of the Amazon Web Services account that owns the VPC origin.</p>"""
    origin_read_timeout: NotRequired["capo_cloudfront.types.integer.integer"]
    """<p>Specifies how long, in seconds, CloudFront waits for a response from the origin. This is also known as the <i>origin response timeout</i>. The minimum timeout is 1 second, the maximum is 120 seconds, and the default (if you don't specify otherwise) is 30 seconds.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/DownloadDistValuesOrigin.html#DownloadDistValuesOriginResponseTimeout">Response timeout</a> in the <i>Amazon CloudFront Developer Guide</i>.</p>"""
    origin_keepalive_timeout: NotRequired["capo_cloudfront.types.integer.integer"]
    """<p>Specifies how long, in seconds, CloudFront persists its connection to the origin. The minimum timeout is 1 second, the maximum is 120 seconds, and the default (if you don't specify otherwise) is 5 seconds.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/DownloadDistValuesOrigin.html#DownloadDistValuesOriginKeepaliveTimeout">Keep-alive timeout (custom origins only)</a> in the <i>Amazon CloudFront Developer Guide</i>.</p>"""
    origin_http_version: NotRequired[
        "capo_cloudfront.types.origin_http_version.OriginHttpVersion"
    ]
    """<p>The HTTP version that CloudFront uses for requests to the VPC origin for this distribution. Valid values are <code>http1.1</code> and <code>http2</code>. If you don't specify a value, CloudFront uses HTTP/1.1.</p> <p>When you specify <code>http2</code>, CloudFront offers HTTP/2 to the origin by using ALPN. If the origin doesn't negotiate HTTP/2, CloudFront uses HTTP/1.1. CloudFront uses HTTP/2 only over Transport Layer Security (TLS) 1.2 or later. Otherwise, it uses HTTP/1.1.</p> <p>If you use a version of an AWS SDK or the AWS CLI that doesn't support this field, an update that sends back a configuration you got from CloudFront removes the value, and CloudFront then uses HTTP/1.1.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/DownloadDistValuesOrigin.html#DownloadDistValuesOriginHttpVersion">Origin HTTP version</a> in the <i>Amazon CloudFront Developer Guide</i>.</p>"""


# --- restXml ser/de ---
def serialize_xml(value: VpcOriginConfig, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    SubElement(el, "VpcOriginId").text = str(value["vpc_origin_id"])
    if "owner_account_id" in value:
        SubElement(el, "OwnerAccountId").text = str(value["owner_account_id"])
    if "origin_read_timeout" in value:
        SubElement(el, "OriginReadTimeout").text = str(value["origin_read_timeout"])
    if "origin_keepalive_timeout" in value:
        SubElement(el, "OriginKeepaliveTimeout").text = str(
            value["origin_keepalive_timeout"]
        )
    if "origin_http_version" in value:
        import capo_cloudfront.types.origin_http_version

        capo_cloudfront.types.origin_http_version.serialize_xml(
            value["origin_http_version"], el, "OriginHttpVersion"
        )


def deserialize_xml(el: Element) -> VpcOriginConfig:
    out: VpcOriginConfig = {}  # type: ignore[typeddict-item]
    child_vpc_origin_id = el.find("VpcOriginId")
    if child_vpc_origin_id is not None:
        out["vpc_origin_id"] = str(child_vpc_origin_id.text or "")
    else:
        out["vpc_origin_id"] = ""
    child_owner_account_id = el.find("OwnerAccountId")
    if child_owner_account_id is not None:
        out["owner_account_id"] = str(child_owner_account_id.text or "")
    child_origin_read_timeout = el.find("OriginReadTimeout")
    if child_origin_read_timeout is not None:
        out["origin_read_timeout"] = int(child_origin_read_timeout.text or "")
    child_origin_keepalive_timeout = el.find("OriginKeepaliveTimeout")
    if child_origin_keepalive_timeout is not None:
        out["origin_keepalive_timeout"] = int(child_origin_keepalive_timeout.text or "")
    child_origin_http_version = el.find("OriginHttpVersion")
    if child_origin_http_version is not None:
        import capo_cloudfront.types.origin_http_version

        out["origin_http_version"] = (
            capo_cloudfront.types.origin_http_version.deserialize_xml(
                child_origin_http_version
            )
        )
    return out
