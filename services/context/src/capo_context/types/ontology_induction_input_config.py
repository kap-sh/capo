"""Generated from Smithy shape ``com.amazonaws.context#OntologyInductionInputConfig``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_context.errors import DeserializationError, SerializationError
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
def serialize_cbor(value: OntologyInductionInputConfig) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"OntologyInductionInputConfig: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "documents" in value:
        import capo_context.types.ontology_induction_documents

        return {
            "documents": capo_context.types.ontology_induction_documents.serialize_cbor(
                value["documents"]
            )
        }
    else:
        raise SerializationError("OntologyInductionInputConfig: no variant present")


def deserialize_cbor(data: dict) -> OntologyInductionInputConfig:
    if data.get("documents") is not None:
        import capo_context.types.ontology_induction_documents

        return {
            "documents": capo_context.types.ontology_induction_documents.deserialize_cbor(
                data["documents"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "OntologyInductionInputConfig: no recognized variant key"
        )


def redact_sensitive(value: OntologyInductionInputConfig) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "documents" in value:
        import capo_context.types.ontology_induction_documents

        out["documents"] = (
            capo_context.types.ontology_induction_documents.redact_sensitive(
                value["documents"]
            )
        )
    return out
