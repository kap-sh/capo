"""Generated from Smithy shape ``com.amazonaws.bedrock#EvaluationPrecomputedRetrieveAndGenerateSourceConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.evaluation_precomputed_rag_source_identifier


class EvaluationPrecomputedRetrieveAndGenerateSourceConfig(TypedDict, closed=True):
    rag_source_identifier: "capo_bedrock.types.evaluation_precomputed_rag_source_identifier.EvaluationPrecomputedRagSourceIdentifier"
    """<p>A label that identifies the RAG source used for a retrieve-and-generate Knowledge Base evaluation job where you provide your own inference response data.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: EvaluationPrecomputedRetrieveAndGenerateSourceConfig,
) -> dict:
    out: dict = {}
    out["ragSourceIdentifier"] = value["rag_source_identifier"]
    return out


def _deserialize_json(
    data: dict,
) -> EvaluationPrecomputedRetrieveAndGenerateSourceConfig:
    out: EvaluationPrecomputedRetrieveAndGenerateSourceConfig = {}  # type: ignore[typeddict-item]
    if data.get("ragSourceIdentifier") is not None:
        out["rag_source_identifier"] = data["ragSourceIdentifier"]
    else:
        out["rag_source_identifier"] = ""
    return out
