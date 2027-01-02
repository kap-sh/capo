"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#GenerationSelection``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import SerializationError
from capo_bedrock_agentcore.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.generation_filters
    import capo_bedrock_agentcore.types.generation_identifiers


class GenerationSelectionFiltersMember(TypedDict, closed=True):
    filters: "capo_bedrock_agentcore.types.generation_filters.GenerationFilters"


class GenerationSelectionIdentifiersMember(TypedDict, closed=True):
    identifiers: (
        "capo_bedrock_agentcore.types.generation_identifiers.GenerationIdentifiers"
    )


GenerationSelection: TypeAlias = (
    GenerationSelectionFiltersMember
    | GenerationSelectionIdentifiersMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: GenerationSelection) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"GenerationSelection: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "filters" in value:
        import capo_bedrock_agentcore.types.generation_filters

        return {
            "filters": capo_bedrock_agentcore.types.generation_filters._serialize_json(
                value["filters"]
            )
        }
    elif "identifiers" in value:
        import capo_bedrock_agentcore.types.generation_identifiers

        return {
            "identifiers": capo_bedrock_agentcore.types.generation_identifiers._serialize_json(
                value["identifiers"]
            )
        }
    else:
        raise SerializationError("GenerationSelection: no variant present")
