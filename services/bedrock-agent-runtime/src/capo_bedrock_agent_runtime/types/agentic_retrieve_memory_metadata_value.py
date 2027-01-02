"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#AgenticRetrieveMemoryMetadataValue``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agent_runtime.errors import SerializationError
from capo_bedrock_agent_runtime.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import datetime

    import capo_bedrock_agent_runtime.types.agentic_retrieve_memory_metadata_string_list
    import capo_bedrock_agent_runtime.types.agentic_retrieve_memory_metadata_string_value


class AgenticRetrieveMemoryMetadataValueStringValueMember(TypedDict, closed=True):
    stringValue: "capo_bedrock_agent_runtime.types.agentic_retrieve_memory_metadata_string_value.AgenticRetrieveMemoryMetadataStringValue"


class AgenticRetrieveMemoryMetadataValueNumberValueMember(TypedDict, closed=True):
    numberValue: "float"


class AgenticRetrieveMemoryMetadataValueStringListValueMember(TypedDict, closed=True):
    stringListValue: "capo_bedrock_agent_runtime.types.agentic_retrieve_memory_metadata_string_list.AgenticRetrieveMemoryMetadataStringList"


class AgenticRetrieveMemoryMetadataValueDateTimeValueMember(TypedDict, closed=True):
    dateTimeValue: "datetime.datetime"


AgenticRetrieveMemoryMetadataValue: TypeAlias = (
    AgenticRetrieveMemoryMetadataValueStringValueMember
    | AgenticRetrieveMemoryMetadataValueNumberValueMember
    | AgenticRetrieveMemoryMetadataValueStringListValueMember
    | AgenticRetrieveMemoryMetadataValueDateTimeValueMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: AgenticRetrieveMemoryMetadataValue) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"AgenticRetrieveMemoryMetadataValue: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "stringValue" in value:
        return {"stringValue": value["stringValue"]}
    elif "numberValue" in value:
        return {
            "numberValue": (
                "NaN"
                if value["numberValue"] != value["numberValue"]
                else "Infinity"
                if value["numberValue"] == float("inf")
                else "-Infinity"
                if value["numberValue"] == float("-inf")
                else value["numberValue"]
            )
        }
    elif "stringListValue" in value:
        import capo_bedrock_agent_runtime.types.agentic_retrieve_memory_metadata_string_list

        return {
            "stringListValue": capo_bedrock_agent_runtime.types.agentic_retrieve_memory_metadata_string_list._serialize_json(
                value["stringListValue"]
            )
        }
    elif "dateTimeValue" in value:
        import capo_bedrock_agent_runtime.types._prelude.timestamp

        return {
            "dateTimeValue": capo_bedrock_agent_runtime.types._prelude.timestamp._serialize_json(
                value["dateTimeValue"]
            )
        }
    else:
        raise SerializationError(
            "AgenticRetrieveMemoryMetadataValue: no variant present"
        )
