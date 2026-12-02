"""Generated from Smithy shape ``com.amazonaws.cloudfront#CustomOriginConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.integer
    import capo_cloudfront.types.ip_address_type
    import capo_cloudfront.types.origin_http_version
    import capo_cloudfront.types.origin_mtls_config
    import capo_cloudfront.types.origin_protocol_policy
    import capo_cloudfront.types.origin_ssl_protocols


class CustomOriginConfig(TypedDict, closed=True):
    http_port: "capo_cloudfront.types.integer.integer"
    """<p>The HTTP port that CloudFront uses to connect to the origin. Specify the HTTP port that the origin listens on.</p>"""
    https_port: "capo_cloudfront.types.integer.integer"
    """<p>The HTTPS port that CloudFront uses to connect to the origin. Specify the HTTPS port that the origin listens on.</p>"""
    origin_protocol_policy: (
        "capo_cloudfront.types.origin_protocol_policy.OriginProtocolPolicy"
    )
    """<p>Specifies the protocol (HTTP or HTTPS) that CloudFront uses to connect to the origin. Valid values are:</p> <ul> <li> <p> <code>http-only</code> – CloudFront always uses HTTP to connect to the origin.</p> </li> <li> <p> <code>match-viewer</code> – CloudFront connects to the origin using the same protocol that the viewer used to connect to CloudFront.</p> </li> <li> <p> <code>https-only</code> – CloudFront always uses HTTPS to connect to the origin.</p> </li> </ul>"""
    origin_ssl_protocols: NotRequired[
        "capo_cloudfront.types.origin_ssl_protocols.OriginSslProtocols"
    ]
    """<p>Specifies the minimum SSL/TLS protocol that CloudFront uses when connecting to your origin over HTTPS. Valid values include <code>SSLv3</code>, <code>TLSv1</code>, <code>TLSv1.1</code>, and <code>TLSv1.2</code>.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/DownloadDistValuesOrigin.html#DownloadDistValuesOriginSSLProtocols">Minimum Origin SSL Protocol</a> in the <i>Amazon CloudFront Developer Guide</i>.</p>"""
    origin_read_timeout: NotRequired["capo_cloudfront.types.integer.integer"]
    """<p>Specifies how long, in seconds, CloudFront waits for a response from the origin. This is also known as the <i>origin response timeout</i>. The minimum timeout is 1 second, the maximum is 120 seconds, and the default (if you don't specify otherwise) is 30 seconds.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/DownloadDistValuesOrigin.html#DownloadDistValuesOriginResponseTimeout">Response timeout</a> in the <i>Amazon CloudFront Developer Guide</i>.</p>"""
    origin_keepalive_timeout: NotRequired["capo_cloudfront.types.integer.integer"]
    """<p>Specifies how long, in seconds, CloudFront persists its connection to the origin. The minimum timeout is 1 second, the maximum is 120 seconds, and the default (if you don't specify otherwise) is 5 seconds.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/DownloadDistValuesOrigin.html#DownloadDistValuesOriginKeepaliveTimeout">Keep-alive timeout (custom origins only)</a> in the <i>Amazon CloudFront Developer Guide</i>.</p>"""
    ip_address_type: NotRequired["capo_cloudfront.types.ip_address_type.IpAddressType"]
    """<p>Specifies which IP protocol CloudFront uses when connecting to your origin. If your origin uses both IPv4 and IPv6 protocols, you can choose <code>dualstack</code> to help optimize reliability.</p>"""
    origin_mtls_config: NotRequired[
        "capo_cloudfront.types.origin_mtls_config.OriginMtlsConfig"
    ]
    """<p>Configures mutual TLS authentication between CloudFront and your origin server.</p>"""
    origin_http_version: NotRequired[
        "capo_cloudfront.types.origin_http_version.OriginHttpVersion"
    ]
    """<p>The HTTP version that CloudFront uses for requests to your custom origin. Valid values are <code>http1.1</code> and <code>http2</code>. If you don't specify a value, CloudFront uses HTTP/1.1.</p> <p>When you specify <code>http2</code>, CloudFront offers HTTP/2 to the origin by using ALPN. If the origin doesn't negotiate HTTP/2, CloudFront uses HTTP/1.1. CloudFront uses HTTP/2 only over Transport Layer Security (TLS) 1.2 or later. Otherwise, it uses HTTP/1.1.</p> <p>If you use a version of an AWS SDK or the AWS CLI that doesn't support this field, an update that sends back a configuration you got from CloudFront removes the value, and CloudFront then uses HTTP/1.1.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/DownloadDistValuesOrigin.html#DownloadDistValuesOriginHttpVersion">Origin HTTP version</a> in the <i>Amazon CloudFront Developer Guide</i>.</p>"""


# --- restXml ser/de ---
def serialize_xml(value: CustomOriginConfig, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    SubElement(el, "HTTPPort").text = str(value["http_port"])
    SubElement(el, "HTTPSPort").text = str(value["https_port"])
    import capo_cloudfront.types.origin_protocol_policy

    capo_cloudfront.types.origin_protocol_policy.serialize_xml(
        value["origin_protocol_policy"], el, "OriginProtocolPolicy"
    )
    if "origin_ssl_protocols" in value:
        import capo_cloudfront.types.origin_ssl_protocols

        capo_cloudfront.types.origin_ssl_protocols.serialize_xml(
            value["origin_ssl_protocols"], el, "OriginSslProtocols"
        )
    if "origin_read_timeout" in value:
        SubElement(el, "OriginReadTimeout").text = str(value["origin_read_timeout"])
    if "origin_keepalive_timeout" in value:
        SubElement(el, "OriginKeepaliveTimeout").text = str(
            value["origin_keepalive_timeout"]
        )
    if "ip_address_type" in value:
        import capo_cloudfront.types.ip_address_type

        capo_cloudfront.types.ip_address_type.serialize_xml(
            value["ip_address_type"], el, "IpAddressType"
        )
    if "origin_mtls_config" in value:
        import capo_cloudfront.types.origin_mtls_config

        capo_cloudfront.types.origin_mtls_config.serialize_xml(
            value["origin_mtls_config"], el, "OriginMtlsConfig"
        )
    if "origin_http_version" in value:
        import capo_cloudfront.types.origin_http_version

        capo_cloudfront.types.origin_http_version.serialize_xml(
            value["origin_http_version"], el, "OriginHttpVersion"
        )


def deserialize_xml(el: Element) -> CustomOriginConfig:
    out: CustomOriginConfig = {}  # type: ignore[typeddict-item]
    child_http_port = el.find("HTTPPort")
    if child_http_port is not None:
        out["http_port"] = int(child_http_port.text or "")
    else:
        out["http_port"] = 0
    child_https_port = el.find("HTTPSPort")
    if child_https_port is not None:
        out["https_port"] = int(child_https_port.text or "")
    else:
        out["https_port"] = 0
    child_origin_protocol_policy = el.find("OriginProtocolPolicy")
    if child_origin_protocol_policy is not None:
        import capo_cloudfront.types.origin_protocol_policy

        out["origin_protocol_policy"] = (
            capo_cloudfront.types.origin_protocol_policy.deserialize_xml(
                child_origin_protocol_policy
            )
        )
    else:
        import typing

        out["origin_protocol_policy"] = typing.cast(
            "capo_cloudfront.types.origin_protocol_policy.OriginProtocolPolicy", ""
        )
    child_origin_ssl_protocols = el.find("OriginSslProtocols")
    if child_origin_ssl_protocols is not None:
        import capo_cloudfront.types.origin_ssl_protocols

        out["origin_ssl_protocols"] = (
            capo_cloudfront.types.origin_ssl_protocols.deserialize_xml(
                child_origin_ssl_protocols
            )
        )
    child_origin_read_timeout = el.find("OriginReadTimeout")
    if child_origin_read_timeout is not None:
        out["origin_read_timeout"] = int(child_origin_read_timeout.text or "")
    child_origin_keepalive_timeout = el.find("OriginKeepaliveTimeout")
    if child_origin_keepalive_timeout is not None:
        out["origin_keepalive_timeout"] = int(child_origin_keepalive_timeout.text or "")
    child_ip_address_type = el.find("IpAddressType")
    if child_ip_address_type is not None:
        import capo_cloudfront.types.ip_address_type

        out["ip_address_type"] = capo_cloudfront.types.ip_address_type.deserialize_xml(
            child_ip_address_type
        )
    child_origin_mtls_config = el.find("OriginMtlsConfig")
    if child_origin_mtls_config is not None:
        import capo_cloudfront.types.origin_mtls_config

        out["origin_mtls_config"] = (
            capo_cloudfront.types.origin_mtls_config.deserialize_xml(
                child_origin_mtls_config
            )
        )
    child_origin_http_version = el.find("OriginHttpVersion")
    if child_origin_http_version is not None:
        import capo_cloudfront.types.origin_http_version

        out["origin_http_version"] = (
            capo_cloudfront.types.origin_http_version.deserialize_xml(
                child_origin_http_version
            )
        )
    return out
