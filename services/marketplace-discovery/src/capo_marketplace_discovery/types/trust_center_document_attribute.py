"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#TrustCenterDocumentAttribute``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.non_empty_string
    import capo_marketplace_discovery.types.resource_content_type
    import capo_marketplace_discovery.types.trust_center_document_access_type


class TrustCenterDocumentAttribute(TypedDict, closed=True):
    content_type: (
        "capo_marketplace_discovery.types.resource_content_type.ResourceContentType"
    )
    """<p>The format of the document resource value.</p>"""
    value: "str"
    """<p>The URL used to download, view, or request access to the document.</p>"""
    display_name: NotRequired["str"]
    """<p>The document name displayed to you.</p>"""
    subject_area: NotRequired[
        "capo_marketplace_discovery.types.non_empty_string.NonEmptyString"
    ]
    """<p>The subject area of the document.</p>"""
    access_type: "capo_marketplace_discovery.types.trust_center_document_access_type.TrustCenterDocumentAccessType"
    """<p>How the document can be accessed.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: TrustCenterDocumentAttribute) -> dict:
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
    if "subject_area" in value:
        out["subjectArea"] = value["subject_area"]
    import capo_marketplace_discovery.types.trust_center_document_access_type

    out["accessType"] = (
        capo_marketplace_discovery.types.trust_center_document_access_type.serialize_json(
            value["access_type"]
        )
    )
    return out


def deserialize_json(data: dict) -> TrustCenterDocumentAttribute:
    out: TrustCenterDocumentAttribute = {}  # type: ignore[typeddict-item]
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
    if data.get("subjectArea") is not None:
        out["subject_area"] = data["subjectArea"]
    if data.get("accessType") is not None:
        import capo_marketplace_discovery.types.trust_center_document_access_type

        out["access_type"] = (
            capo_marketplace_discovery.types.trust_center_document_access_type.deserialize_json(
                data["accessType"]
            )
        )
    else:
        import typing

        out["access_type"] = typing.cast(
            "capo_marketplace_discovery.types.trust_center_document_access_type.TrustCenterDocumentAccessType",
            "",
        )
    return out
