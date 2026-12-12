"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#SellerComplianceDocument``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.resource_content_type
    import capo_marketplace_discovery.types.seller_compliance_document_type


class SellerComplianceDocument(TypedDict, closed=True):
    content_type: (
        "capo_marketplace_discovery.types.resource_content_type.ResourceContentType"
    )
    """<p>The format of the document value.</p>"""
    value: "str"
    """<p>The document value.</p>"""
    display_name: NotRequired["str"]
    """<p>The document name.</p>"""
    document_type: "capo_marketplace_discovery.types.seller_compliance_document_type.SellerComplianceDocumentType"
    """<p>The type of compliance document.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: SellerComplianceDocument) -> dict:
    out: dict = {}
    import capo_marketplace_discovery.types.resource_content_type

    out["contentType"] = (
        capo_marketplace_discovery.types.resource_content_type.serialize_json(
            value["content_type"]
        )
    )
    out["value"] = value["value"]
    if "display_name" in value:
        out["displayName"] = value["display_name"]
    import capo_marketplace_discovery.types.seller_compliance_document_type

    out["documentType"] = (
        capo_marketplace_discovery.types.seller_compliance_document_type.serialize_json(
            value["document_type"]
        )
    )
    return out


def deserialize_json(data: dict) -> SellerComplianceDocument:
    out: SellerComplianceDocument = {}  # type: ignore[typeddict-item]
    if data.get("contentType") is not None:
        import capo_marketplace_discovery.types.resource_content_type

        out["content_type"] = (
            capo_marketplace_discovery.types.resource_content_type.deserialize_json(
                data["contentType"]
            )
        )
    else:
        import typing

        out["content_type"] = typing.cast(
            "capo_marketplace_discovery.types.resource_content_type.ResourceContentType",
            "",
        )
    if data.get("value") is not None:
        out["value"] = data["value"]
    else:
        out["value"] = ""
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("documentType") is not None:
        import capo_marketplace_discovery.types.seller_compliance_document_type

        out["document_type"] = (
            capo_marketplace_discovery.types.seller_compliance_document_type.deserialize_json(
                data["documentType"]
            )
        )
    else:
        import typing

        out["document_type"] = typing.cast(
            "capo_marketplace_discovery.types.seller_compliance_document_type.SellerComplianceDocumentType",
            "",
        )
    return out
