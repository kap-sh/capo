"""Generated from Smithy shape ``com.amazonaws.context#OntologyInductionInputConfig``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_context.errors import SerializationError
from capo_context.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_context.types.ontology_induction_documents


class OntologyInductionInputConfigDocumentsMember(TypedDict, closed=True):
    documents: (
        "capo_context.types.ontology_induction_documents.OntologyInductionDocuments"
    )


OntologyInductionInputConfig: TypeAlias = (
    OntologyInductionInputConfigDocumentsMember | UnknownUnionMember
)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: OntologyInductionInputConfig) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"OntologyInductionInputConfig: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "documents" in value:
        import capo_context.types.ontology_induction_documents

        return {
            "documents": capo_context.types.ontology_induction_documents._serialize_cbor(
                value["documents"]
            )
        }
    else:
        raise SerializationError("OntologyInductionInputConfig: no variant present")


def _redact_sensitive(value: OntologyInductionInputConfig) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "documents" in value:
        import capo_context.types.ontology_induction_documents

        out["documents"] = (
            capo_context.types.ontology_induction_documents._redact_sensitive(
                value["documents"]
            )
        )
    return out
