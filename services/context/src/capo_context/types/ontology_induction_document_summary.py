"""Generated from Smithy shape ``com.amazonaws.context#OntologyInductionDocumentSummary``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.ontology_induction_document_content_type
    import capo_context.types.ontology_induction_document_name


class OntologyInductionDocumentSummary(TypedDict, closed=True):
    name: "capo_context.types.ontology_induction_document_name.OntologyInductionDocumentName"
    """<p>The document's name, as uploaded.</p>"""
    size_bytes: NotRequired["int"]
    """<p>The document's size in bytes.</p>"""
    content_type: NotRequired[
        "capo_context.types.ontology_induction_document_content_type.OntologyInductionDocumentContentType"
    ]
    """<p>The document's content type, as declared in the StartOntologyInduction request. Absent only for an induction started before StartOntologyInduction required a content type.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: OntologyInductionDocumentSummary) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "size_bytes" in value:
        out["sizeBytes"] = value["size_bytes"]
    if "content_type" in value:
        import capo_context.types.ontology_induction_document_content_type

        out["contentType"] = (
            capo_context.types.ontology_induction_document_content_type.serialize_cbor(
                value["content_type"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> OntologyInductionDocumentSummary:
    out: OntologyInductionDocumentSummary = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("sizeBytes") is not None:
        out["size_bytes"] = data["sizeBytes"]
    if data.get("contentType") is not None:
        import capo_context.types.ontology_induction_document_content_type

        out["content_type"] = (
            capo_context.types.ontology_induction_document_content_type.deserialize_cbor(
                data["contentType"]
            )
        )
    return out


def redact_sensitive(value: OntologyInductionDocumentSummary) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    return out
