"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#ImageExtractionCategory``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_data_automation.types.image_extraction_category_types
    import capo_bedrock_data_automation.types.state


class ImageExtractionCategory(TypedDict, closed=True):
    state: "capo_bedrock_data_automation.types.state.State"
    types: NotRequired[
        "capo_bedrock_data_automation.types.image_extraction_category_types.ImageExtractionCategoryTypes"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: ImageExtractionCategory) -> dict:
    out: dict = {}
    import capo_bedrock_data_automation.types.state

    out["state"] = capo_bedrock_data_automation.types.state._serialize_json(
        value["state"]
    )
    if "types" in value:
        import capo_bedrock_data_automation.types.image_extraction_category_types

        out["types"] = (
            capo_bedrock_data_automation.types.image_extraction_category_types._serialize_json(
                value["types"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ImageExtractionCategory:
    out: ImageExtractionCategory = {}  # type: ignore[typeddict-item]
    if data.get("state") is not None:
        import capo_bedrock_data_automation.types.state

        out["state"] = capo_bedrock_data_automation.types.state._deserialize_json(
            data["state"]
        )
    else:
        import typing

        out["state"] = typing.cast("capo_bedrock_data_automation.types.state.State", "")
    if data.get("types") is not None:
        import capo_bedrock_data_automation.types.image_extraction_category_types

        out["types"] = (
            capo_bedrock_data_automation.types.image_extraction_category_types._deserialize_json(
                data["types"]
            )
        )
    return out
