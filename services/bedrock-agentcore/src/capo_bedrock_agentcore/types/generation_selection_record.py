"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#GenerationSelectionRecord``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import DeserializationError
from capo_bedrock_agentcore.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.generation_filters
    import capo_bedrock_agentcore.types.generation_identifier_counts


class GenerationSelectionRecordFiltersMember(TypedDict, closed=True):
    filters: "capo_bedrock_agentcore.types.generation_filters.GenerationFilters"


class GenerationSelectionRecordIdentifiersMember(TypedDict, closed=True):
    identifiers: "capo_bedrock_agentcore.types.generation_identifier_counts.GenerationIdentifierCounts"


GenerationSelectionRecord: TypeAlias = (
    GenerationSelectionRecordFiltersMember
    | GenerationSelectionRecordIdentifiersMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GenerationSelectionRecord:
    if data.get("filters") is not None:
        import capo_bedrock_agentcore.types.generation_filters

        return {
            "filters": capo_bedrock_agentcore.types.generation_filters._deserialize_json(
                data["filters"]
            )
        }
    elif data.get("identifiers") is not None:
        import capo_bedrock_agentcore.types.generation_identifier_counts

        return {
            "identifiers": capo_bedrock_agentcore.types.generation_identifier_counts._deserialize_json(
                data["identifiers"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "GenerationSelectionRecord: no recognized variant key"
        )
