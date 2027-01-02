"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#UploaderConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_kinesis_video.errors import DeserializationError

if TYPE_CHECKING:
    import capo_kinesis_video.types.schedule_config


class UploaderConfig(TypedDict, closed=True):
    schedule_config: "capo_kinesis_video.types.schedule_config.ScheduleConfig"
    """<p>The configuration that consists of the <code>ScheduleExpression</code> and the <code>DurationInMinutes</code> details that specify the scheduling to record from a camera, or local media file, onto the Edge Agent. If the <code>ScheduleConfig</code> is not provided in this <code>UploaderConfig</code>, then the Edge Agent will upload at regular intervals (every 1 hour).</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UploaderConfig) -> dict:
    out: dict = {}
    import capo_kinesis_video.types.schedule_config

    out["ScheduleConfig"] = capo_kinesis_video.types.schedule_config._serialize_json(
        value["schedule_config"]
    )
    return out


def _deserialize_json(data: dict) -> UploaderConfig:
    out: UploaderConfig = {}  # type: ignore[typeddict-item]
    if data.get("ScheduleConfig") is not None:
        import capo_kinesis_video.types.schedule_config

        out["schedule_config"] = (
            capo_kinesis_video.types.schedule_config._deserialize_json(
                data["ScheduleConfig"]
            )
        )
    else:
        raise DeserializationError("UploaderConfig.schedule_config required")
    return out
