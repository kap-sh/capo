"""Generated from Smithy shape ``com.amazonaws.cloudfront#CreateTrustStoreRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.boolean
    import capo_cloudfront.types.ca_certificates_bundle_source
    import capo_cloudfront.types.string
    import capo_cloudfront.types.tags


class CreateTrustStoreRequest(TypedDict, closed=True):
    name: "capo_cloudfront.types.string.string"
    """<p>A name for the trust store.</p>"""
    ca_certificates_bundle_source: (
        "capo_cloudfront.types.ca_certificates_bundle_source.CaCertificatesBundleSource"
    )
    """<p>The CA certificates bundle source for the trust store.</p>"""
    use_client_certificate_ocsp_endpoint: NotRequired[
        "capo_cloudfront.types.boolean.boolean"
    ]
    """<p>A boolean. When true, performs real-time certificate revocation checks by querying the OCSP endpoint specified within the client certificate.</p>"""
    tags: NotRequired["capo_cloudfront.types.tags.Tags"]


# --- restXml ser/de ---
def _serialize_xml(value: CreateTrustStoreRequest, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    SubElement(el, "Name").text = str(value["name"])
    import capo_cloudfront.types.ca_certificates_bundle_source

    capo_cloudfront.types.ca_certificates_bundle_source._serialize_xml(
        value["ca_certificates_bundle_source"], el, "CaCertificatesBundleSource"
    )
    if "use_client_certificate_ocsp_endpoint" in value:
        SubElement(el, "UseClientCertificateOCSPEndpoint").text = (
            "true" if value["use_client_certificate_ocsp_endpoint"] else "false"
        )
    if "tags" in value:
        import capo_cloudfront.types.tags

        capo_cloudfront.types.tags._serialize_xml(value["tags"], el, "Tags")
