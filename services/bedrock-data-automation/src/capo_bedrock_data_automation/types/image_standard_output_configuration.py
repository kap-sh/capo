"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#ImageStandardOutputConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_data_automation.types.image_standard_extraction
    import capo_bedrock_data_automation.types.image_standard_generative_field


class ImageStandardOutputConfiguration(TypedDict, closed=True):
    extraction: NotRequired[
        "capo_bedrock_data_automation.types.image_standard_extraction.ImageStandardExtraction"
    ]
    generative_field: NotRequired[
        "capo_bedrock_data_automation.types.image_standard_generative_field.ImageStandardGenerativeField"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: ImageStandardOutputConfiguration) -> dict:
    out: dict = {}
    if "extraction" in value:
        import capo_bedrock_data_automation.types.image_standard_extraction

        out["extraction"] = (
            capo_bedrock_data_automation.types.image_standard_extraction._serialize_json(
                value["extraction"]
            )
        )
    if "generative_field" in value:
        import capo_bedrock_data_automation.types.image_standard_generative_field

        out["generativeField"] = (
            capo_bedrock_data_automation.types.image_standard_generative_field._serialize_json(
                value["generative_field"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ImageStandardOutputConfiguration:
    out: ImageStandardOutputConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("extraction") is not None:
        import capo_bedrock_data_automation.types.image_standard_extraction

        out["extraction"] = (
            capo_bedrock_data_automation.types.image_standard_extraction._deserialize_json(
                data["extraction"]
            )
        )
    if data.get("generativeField") is not None:
        import capo_bedrock_data_automation.types.image_standard_generative_field

        out["generative_field"] = (
            capo_bedrock_data_automation.types.image_standard_generative_field._deserialize_json(
                data["generativeField"]
            )
        )
    return out
