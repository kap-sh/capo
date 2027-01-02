"""Generated from Smithy shape ``com.amazonaws.context#OntologyInductionInputConfigSummary``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_context.errors import DeserializationError
from capo_context.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_context.types.ontology_induction_document_summaries


class OntologyInductionInputConfigSummaryDocumentsMember(TypedDict, closed=True):
    documents: "capo_context.types.ontology_induction_document_summaries.OntologyInductionDocumentSummaries"


OntologyInductionInputConfigSummary: TypeAlias = (
    OntologyInductionInputConfigSummaryDocumentsMember | UnknownUnionMember
)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> OntologyInductionInputConfigSummary:
    if data.get("documents") is not None:
        import capo_context.types.ontology_induction_document_summaries

        return {
            "documents": capo_context.types.ontology_induction_document_summaries._deserialize_cbor(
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
            "OntologyInductionInputConfigSummary: no recognized variant key"
        )


def _redact_sensitive(value: OntologyInductionInputConfigSummary) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "documents" in value:
        import capo_context.types.ontology_induction_document_summaries

        out["documents"] = (
            capo_context.types.ontology_induction_document_summaries._redact_sensitive(
                value["documents"]
            )
        )
    return out
