"""Generated from Smithy shape ``com.amazonaws.context#OntologyInductionDocument``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.ontology_induction_document_content
    import capo_context.types.ontology_induction_document_content_type
    import capo_context.types.ontology_induction_document_name


class OntologyInductionDocument(TypedDict, closed=True):
    name: "capo_context.types.ontology_induction_document_name.OntologyInductionDocumentName"
    """<p>The name of the document. Each document in the request needs its own name, and the name only labels the document, whose type <code>contentType</code> sets.</p>"""
    content_type: "capo_context.types.ontology_induction_document_content_type.OntologyInductionDocumentContentType"
    """<p>The document's type. Its bytes must be a real document of this type. Otherwise the request fails with ValidationException.</p>"""
    content: "capo_context.types.ontology_induction_document_content.OntologyInductionDocumentContent"
    """<p>The content of the document, of the type that <code>contentType</code> specifies. Each document can be up to 10,485,760 bytes (10 MiB), and all the documents in the request together up to 10 MiB.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: OntologyInductionDocument) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    import capo_context.types.ontology_induction_document_content_type

    out["contentType"] = (
        capo_context.types.ontology_induction_document_content_type._serialize_cbor(
            value["content_type"]
        )
    )
    import capo_context.types.ontology_induction_document_content

    out["content"] = (
        capo_context.types.ontology_induction_document_content._serialize_cbor(
            value["content"]
        )
    )
    return out


def _redact_sensitive(value: OntologyInductionDocument) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    if "content" in value:
        out["content"] = "*** Sensitive Data Redacted ***"
    return out
