"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#DocumentStandardOutputConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_data_automation.types.document_output_format
    import capo_bedrock_data_automation.types.document_standard_extraction
    import capo_bedrock_data_automation.types.document_standard_generative_field


class DocumentStandardOutputConfiguration(TypedDict, closed=True):
    extraction: NotRequired[
        "capo_bedrock_data_automation.types.document_standard_extraction.DocumentStandardExtraction"
    ]
    generative_field: NotRequired[
        "capo_bedrock_data_automation.types.document_standard_generative_field.DocumentStandardGenerativeField"
    ]
    output_format: NotRequired[
        "capo_bedrock_data_automation.types.document_output_format.DocumentOutputFormat"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: DocumentStandardOutputConfiguration) -> dict:
    out: dict = {}
    if "extraction" in value:
        import capo_bedrock_data_automation.types.document_standard_extraction

        out["extraction"] = (
            capo_bedrock_data_automation.types.document_standard_extraction._serialize_json(
                value["extraction"]
            )
        )
    if "generative_field" in value:
        import capo_bedrock_data_automation.types.document_standard_generative_field

        out["generativeField"] = (
            capo_bedrock_data_automation.types.document_standard_generative_field._serialize_json(
                value["generative_field"]
            )
        )
    if "output_format" in value:
        import capo_bedrock_data_automation.types.document_output_format

        out["outputFormat"] = (
            capo_bedrock_data_automation.types.document_output_format._serialize_json(
                value["output_format"]
            )
        )
    return out


def _deserialize_json(data: dict) -> DocumentStandardOutputConfiguration:
    out: DocumentStandardOutputConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("extraction") is not None:
        import capo_bedrock_data_automation.types.document_standard_extraction

        out["extraction"] = (
            capo_bedrock_data_automation.types.document_standard_extraction._deserialize_json(
                data["extraction"]
            )
        )
    if data.get("generativeField") is not None:
        import capo_bedrock_data_automation.types.document_standard_generative_field

        out["generative_field"] = (
            capo_bedrock_data_automation.types.document_standard_generative_field._deserialize_json(
                data["generativeField"]
            )
        )
    if data.get("outputFormat") is not None:
        import capo_bedrock_data_automation.types.document_output_format

        out["output_format"] = (
            capo_bedrock_data_automation.types.document_output_format._deserialize_json(
                data["outputFormat"]
            )
        )
    return out
