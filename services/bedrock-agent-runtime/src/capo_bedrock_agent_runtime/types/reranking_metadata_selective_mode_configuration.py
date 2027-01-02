"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#RerankingMetadataSelectiveModeConfiguration``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agent_runtime.errors import SerializationError
from capo_bedrock_agent_runtime.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.fields_for_reranking


class RerankingMetadataSelectiveModeConfigurationFieldsToIncludeMember(
    TypedDict, closed=True
):
    fieldsToInclude: (
        "capo_bedrock_agent_runtime.types.fields_for_reranking.FieldsForReranking"
    )


class RerankingMetadataSelectiveModeConfigurationFieldsToExcludeMember(
    TypedDict, closed=True
):
    fieldsToExclude: (
        "capo_bedrock_agent_runtime.types.fields_for_reranking.FieldsForReranking"
    )


RerankingMetadataSelectiveModeConfiguration: TypeAlias = (
    RerankingMetadataSelectiveModeConfigurationFieldsToIncludeMember
    | RerankingMetadataSelectiveModeConfigurationFieldsToExcludeMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: RerankingMetadataSelectiveModeConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RerankingMetadataSelectiveModeConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "fieldsToInclude" in value:
        import capo_bedrock_agent_runtime.types.fields_for_reranking

        return {
            "fieldsToInclude": capo_bedrock_agent_runtime.types.fields_for_reranking._serialize_json(
                value["fieldsToInclude"]
            )
        }
    elif "fieldsToExclude" in value:
        import capo_bedrock_agent_runtime.types.fields_for_reranking

        return {
            "fieldsToExclude": capo_bedrock_agent_runtime.types.fields_for_reranking._serialize_json(
                value["fieldsToExclude"]
            )
        }
    else:
        raise SerializationError(
            "RerankingMetadataSelectiveModeConfiguration: no variant present"
        )


def _redact_sensitive(
    value: RerankingMetadataSelectiveModeConfiguration,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "fieldsToInclude" in value:
        out["fieldsToInclude"] = "*** Sensitive Data Redacted ***"
    if "fieldsToExclude" in value:
        out["fieldsToExclude"] = "*** Sensitive Data Redacted ***"
    return out
