"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#DocumentExtractionGranularityTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_data_automation.types.document_extraction_granularity_type

DocumentExtractionGranularityTypes: TypeAlias = list[
    "capo_bedrock_data_automation.types.document_extraction_granularity_type.DocumentExtractionGranularityType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DocumentExtractionGranularityTypes) -> list:
    import capo_bedrock_data_automation.types.document_extraction_granularity_type

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_data_automation.types.document_extraction_granularity_type._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> DocumentExtractionGranularityTypes:
    import capo_bedrock_data_automation.types.document_extraction_granularity_type

    out: DocumentExtractionGranularityTypes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_data_automation.types.document_extraction_granularity_type._deserialize_json(
                item
            )
        )
    return out
