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
def serialize_cbor(value: OntologyInductionDocument) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    import capo_context.types.ontology_induction_document_content_type

    out["contentType"] = (
        capo_context.types.ontology_induction_document_content_type.serialize_cbor(
            value["content_type"]
        )
    )
    import capo_context.types.ontology_induction_document_content

    out["content"] = (
        capo_context.types.ontology_induction_document_content.serialize_cbor(
            value["content"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> OntologyInductionDocument:
    out: OntologyInductionDocument = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("contentType") is not None:
        import capo_context.types.ontology_induction_document_content_type

        out["content_type"] = (
            capo_context.types.ontology_induction_document_content_type.deserialize_cbor(
                data["contentType"]
            )
        )
    else:
        import typing

        out["content_type"] = typing.cast(
            "capo_context.types.ontology_induction_document_content_type.OntologyInductionDocumentContentType",
            "",
        )
    if data.get("content") is not None:
        import capo_context.types.ontology_induction_document_content

        out["content"] = (
            capo_context.types.ontology_induction_document_content.deserialize_cbor(
                data["content"]
            )
        )
    else:
        out["content"] = b""
    return out


def redact_sensitive(value: OntologyInductionDocument) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    if "content" in value:
        out["content"] = "*** Sensitive Data Redacted ***"
    return out
