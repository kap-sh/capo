"""Generated from Smithy shape ``com.amazonaws.medialive#VideoSelectorSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.video_selector_pid
    import capo_medialive.types.video_selector_program_id


class VideoSelectorSettings(TypedDict, closed=True):
    video_selector_pid: NotRequired[
        "capo_medialive.types.video_selector_pid.VideoSelectorPid"
    ]
    video_selector_program_id: NotRequired[
        "capo_medialive.types.video_selector_program_id.VideoSelectorProgramId"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: VideoSelectorSettings) -> dict:
    out: dict = {}
    if "video_selector_pid" in value:
        import capo_medialive.types.video_selector_pid

        out["videoSelectorPid"] = (
            capo_medialive.types.video_selector_pid._serialize_json(
                value["video_selector_pid"]
            )
        )
    if "video_selector_program_id" in value:
        import capo_medialive.types.video_selector_program_id

        out["videoSelectorProgramId"] = (
            capo_medialive.types.video_selector_program_id._serialize_json(
                value["video_selector_program_id"]
            )
        )
    return out


def _deserialize_json(data: dict) -> VideoSelectorSettings:
    out: VideoSelectorSettings = {}  # type: ignore[typeddict-item]
    if data.get("videoSelectorPid") is not None:
        import capo_medialive.types.video_selector_pid

        out["video_selector_pid"] = (
            capo_medialive.types.video_selector_pid._deserialize_json(
                data["videoSelectorPid"]
            )
        )
    if data.get("videoSelectorProgramId") is not None:
        import capo_medialive.types.video_selector_program_id

        out["video_selector_program_id"] = (
            capo_medialive.types.video_selector_program_id._deserialize_json(
                data["videoSelectorProgramId"]
            )
        )
    return out
