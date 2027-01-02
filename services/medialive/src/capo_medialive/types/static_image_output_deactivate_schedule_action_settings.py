"""Generated from Smithy shape ``com.amazonaws.medialive#StaticImageOutputDeactivateScheduleActionSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__integer_min0
    import capo_medialive.types.__integer_min0_max7
    import capo_medialive.types.__list_of__string


class StaticImageOutputDeactivateScheduleActionSettings(TypedDict, closed=True):
    fade_out: NotRequired["capo_medialive.types.__integer_min0.__integerMin0"]
    """The time in milliseconds for the image to fade out. Default is 0 (no fade-out)."""
    layer: NotRequired["capo_medialive.types.__integer_min0_max7.__integerMin0Max7"]
    """The image overlay layer to deactivate, 0 to 7. Default is 0."""
    output_names: NotRequired["capo_medialive.types.__list_of__string.__listOf__string"]
    """The name(s) of the output(s) the deactivation should apply to."""


# --- restJson1 ser/de ---
def _serialize_json(value: StaticImageOutputDeactivateScheduleActionSettings) -> dict:
    out: dict = {}
    if "fade_out" in value:
        out["fadeOut"] = value["fade_out"]
    if "layer" in value:
        out["layer"] = value["layer"]
    if "output_names" in value:
        import capo_medialive.types.__list_of__string

        out["outputNames"] = capo_medialive.types.__list_of__string._serialize_json(
            value["output_names"]
        )
    return out


def _deserialize_json(data: dict) -> StaticImageOutputDeactivateScheduleActionSettings:
    out: StaticImageOutputDeactivateScheduleActionSettings = {}  # type: ignore[typeddict-item]
    if data.get("fadeOut") is not None:
        out["fade_out"] = data["fadeOut"]
    if data.get("layer") is not None:
        out["layer"] = data["layer"]
    if data.get("outputNames") is not None:
        import capo_medialive.types.__list_of__string

        out["output_names"] = capo_medialive.types.__list_of__string._deserialize_json(
            data["outputNames"]
        )
    return out
