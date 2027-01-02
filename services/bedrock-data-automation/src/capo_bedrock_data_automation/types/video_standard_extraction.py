"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#VideoStandardExtraction``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_bedrock_data_automation.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bedrock_data_automation.types.video_bounding_box
    import capo_bedrock_data_automation.types.video_extraction_category


class VideoStandardExtraction(TypedDict, closed=True):
    category: "capo_bedrock_data_automation.types.video_extraction_category.VideoExtractionCategory"
    bounding_box: (
        "capo_bedrock_data_automation.types.video_bounding_box.VideoBoundingBox"
    )


# --- restJson1 ser/de ---
def _serialize_json(value: VideoStandardExtraction) -> dict:
    out: dict = {}
    import capo_bedrock_data_automation.types.video_extraction_category

    out["category"] = (
        capo_bedrock_data_automation.types.video_extraction_category._serialize_json(
            value["category"]
        )
    )
    import capo_bedrock_data_automation.types.video_bounding_box

    out["boundingBox"] = (
        capo_bedrock_data_automation.types.video_bounding_box._serialize_json(
            value["bounding_box"]
        )
    )
    return out


def _deserialize_json(data: dict) -> VideoStandardExtraction:
    out: VideoStandardExtraction = {}  # type: ignore[typeddict-item]
    if data.get("category") is not None:
        import capo_bedrock_data_automation.types.video_extraction_category

        out["category"] = (
            capo_bedrock_data_automation.types.video_extraction_category._deserialize_json(
                data["category"]
            )
        )
    else:
        raise DeserializationError("VideoStandardExtraction.category required")
    if data.get("boundingBox") is not None:
        import capo_bedrock_data_automation.types.video_bounding_box

        out["bounding_box"] = (
            capo_bedrock_data_automation.types.video_bounding_box._deserialize_json(
                data["boundingBox"]
            )
        )
    else:
        raise DeserializationError("VideoStandardExtraction.bounding_box required")
    return out
