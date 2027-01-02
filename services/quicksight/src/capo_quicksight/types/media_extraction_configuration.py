"""Generated from Smithy shape ``com.amazonaws.quicksight#MediaExtractionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.audio_extraction_configuration
    import capo_quicksight.types.image_extraction_configuration
    import capo_quicksight.types.video_extraction_configuration


class MediaExtractionConfiguration(TypedDict, closed=True):
    image_extraction_configuration: NotRequired[
        "capo_quicksight.types.image_extraction_configuration.ImageExtractionConfiguration"
    ]
    """<p>The configuration for image extraction.</p>"""
    audio_extraction_configuration: NotRequired[
        "capo_quicksight.types.audio_extraction_configuration.AudioExtractionConfiguration"
    ]
    """<p>The configuration for audio extraction.</p>"""
    video_extraction_configuration: NotRequired[
        "capo_quicksight.types.video_extraction_configuration.VideoExtractionConfiguration"
    ]
    """<p>The configuration for video extraction.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MediaExtractionConfiguration) -> dict:
    out: dict = {}
    if "image_extraction_configuration" in value:
        import capo_quicksight.types.image_extraction_configuration

        out["imageExtractionConfiguration"] = (
            capo_quicksight.types.image_extraction_configuration._serialize_json(
                value["image_extraction_configuration"]
            )
        )
    if "audio_extraction_configuration" in value:
        import capo_quicksight.types.audio_extraction_configuration

        out["audioExtractionConfiguration"] = (
            capo_quicksight.types.audio_extraction_configuration._serialize_json(
                value["audio_extraction_configuration"]
            )
        )
    if "video_extraction_configuration" in value:
        import capo_quicksight.types.video_extraction_configuration

        out["videoExtractionConfiguration"] = (
            capo_quicksight.types.video_extraction_configuration._serialize_json(
                value["video_extraction_configuration"]
            )
        )
    return out


def _deserialize_json(data: dict) -> MediaExtractionConfiguration:
    out: MediaExtractionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("imageExtractionConfiguration") is not None:
        import capo_quicksight.types.image_extraction_configuration

        out["image_extraction_configuration"] = (
            capo_quicksight.types.image_extraction_configuration._deserialize_json(
                data["imageExtractionConfiguration"]
            )
        )
    if data.get("audioExtractionConfiguration") is not None:
        import capo_quicksight.types.audio_extraction_configuration

        out["audio_extraction_configuration"] = (
            capo_quicksight.types.audio_extraction_configuration._deserialize_json(
                data["audioExtractionConfiguration"]
            )
        )
    if data.get("videoExtractionConfiguration") is not None:
        import capo_quicksight.types.video_extraction_configuration

        out["video_extraction_configuration"] = (
            capo_quicksight.types.video_extraction_configuration._deserialize_json(
                data["videoExtractionConfiguration"]
            )
        )
    return out
