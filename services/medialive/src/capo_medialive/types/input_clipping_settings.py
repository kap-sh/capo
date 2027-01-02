"""Generated from Smithy shape ``com.amazonaws.medialive#InputClippingSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.input_timecode_source
    import capo_medialive.types.start_timecode
    import capo_medialive.types.stop_timecode


class InputClippingSettings(TypedDict, closed=True):
    input_timecode_source: NotRequired[
        "capo_medialive.types.input_timecode_source.InputTimecodeSource"
    ]
    """The source of the timecodes in the source being clipped."""
    start_timecode: NotRequired["capo_medialive.types.start_timecode.StartTimecode"]
    """Settings to identify the start of the clip."""
    stop_timecode: NotRequired["capo_medialive.types.stop_timecode.StopTimecode"]
    """Settings to identify the end of the clip."""


# --- restJson1 ser/de ---
def _serialize_json(value: InputClippingSettings) -> dict:
    out: dict = {}
    if "input_timecode_source" in value:
        import capo_medialive.types.input_timecode_source

        out["inputTimecodeSource"] = (
            capo_medialive.types.input_timecode_source._serialize_json(
                value["input_timecode_source"]
            )
        )
    if "start_timecode" in value:
        import capo_medialive.types.start_timecode

        out["startTimecode"] = capo_medialive.types.start_timecode._serialize_json(
            value["start_timecode"]
        )
    if "stop_timecode" in value:
        import capo_medialive.types.stop_timecode

        out["stopTimecode"] = capo_medialive.types.stop_timecode._serialize_json(
            value["stop_timecode"]
        )
    return out


def _deserialize_json(data: dict) -> InputClippingSettings:
    out: InputClippingSettings = {}  # type: ignore[typeddict-item]
    if data.get("inputTimecodeSource") is not None:
        import capo_medialive.types.input_timecode_source

        out["input_timecode_source"] = (
            capo_medialive.types.input_timecode_source._deserialize_json(
                data["inputTimecodeSource"]
            )
        )
    if data.get("startTimecode") is not None:
        import capo_medialive.types.start_timecode

        out["start_timecode"] = capo_medialive.types.start_timecode._deserialize_json(
            data["startTimecode"]
        )
    if data.get("stopTimecode") is not None:
        import capo_medialive.types.stop_timecode

        out["stop_timecode"] = capo_medialive.types.stop_timecode._deserialize_json(
            data["stopTimecode"]
        )
    return out
