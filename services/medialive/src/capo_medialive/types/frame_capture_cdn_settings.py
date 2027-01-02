"""Generated from Smithy shape ``com.amazonaws.medialive#FrameCaptureCdnSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.frame_capture_s3_settings


class FrameCaptureCdnSettings(TypedDict, closed=True):
    frame_capture_s3_settings: NotRequired[
        "capo_medialive.types.frame_capture_s3_settings.FrameCaptureS3Settings"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: FrameCaptureCdnSettings) -> dict:
    out: dict = {}
    if "frame_capture_s3_settings" in value:
        import capo_medialive.types.frame_capture_s3_settings

        out["frameCaptureS3Settings"] = (
            capo_medialive.types.frame_capture_s3_settings._serialize_json(
                value["frame_capture_s3_settings"]
            )
        )
    return out


def _deserialize_json(data: dict) -> FrameCaptureCdnSettings:
    out: FrameCaptureCdnSettings = {}  # type: ignore[typeddict-item]
    if data.get("frameCaptureS3Settings") is not None:
        import capo_medialive.types.frame_capture_s3_settings

        out["frame_capture_s3_settings"] = (
            capo_medialive.types.frame_capture_s3_settings._deserialize_json(
                data["frameCaptureS3Settings"]
            )
        )
    return out
