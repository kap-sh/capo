"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#AgenticRetrieveMemoryMetadataFilterRight``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agent_runtime.errors import SerializationError
from capo_bedrock_agent_runtime.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.agentic_retrieve_memory_metadata_value


class AgenticRetrieveMemoryMetadataFilterRightMetadataValueMember(
    TypedDict, closed=True
):
    metadataValue: "capo_bedrock_agent_runtime.types.agentic_retrieve_memory_metadata_value.AgenticRetrieveMemoryMetadataValue"


AgenticRetrieveMemoryMetadataFilterRight: TypeAlias = (
    AgenticRetrieveMemoryMetadataFilterRightMetadataValueMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: AgenticRetrieveMemoryMetadataFilterRight) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"AgenticRetrieveMemoryMetadataFilterRight: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "metadataValue" in value:
        import capo_bedrock_agent_runtime.types.agentic_retrieve_memory_metadata_value

        return {
            "metadataValue": capo_bedrock_agent_runtime.types.agentic_retrieve_memory_metadata_value._serialize_json(
                value["metadataValue"]
            )
        }
    else:
        raise SerializationError(
            "AgenticRetrieveMemoryMetadataFilterRight: no variant present"
        )
