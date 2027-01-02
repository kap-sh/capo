"""Generated from Smithy shape ``com.amazonaws.mediaconvert#MotionImageInserter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__integer_min1_max2147483647
    import capo_mediaconvert.types.__string_min11_max11_pattern01_d20305_d205_d
    import capo_mediaconvert.types.__string_min14_pattern_s3_mov09_png_https_mov09_png
    import capo_mediaconvert.types.motion_image_insertion_framerate
    import capo_mediaconvert.types.motion_image_insertion_mode
    import capo_mediaconvert.types.motion_image_insertion_offset
    import capo_mediaconvert.types.motion_image_playback


class MotionImageInserter(TypedDict, closed=True):
    duration: NotRequired[
        "capo_mediaconvert.types.__integer_min1_max2147483647.__integerMin1Max2147483647"
    ]
    """Optional. Specify how long, in milliseconds, the motion overlay remains on your video, starting from the Start time. If you don't specify a Start time, the duration starts at the first frame of your video and continues across your inputs. MediaConvert rounds the duration to the nearest frame of your video, with a minimum of one frame. When you specify a Start time, Duration must be less than 24 hours, and if the overlay continues past midnight, your input timecode must reach the Start time before midnight. You can specify Duration or End time, but not both."""
    end_time: NotRequired[
        "capo_mediaconvert.types.__string_min11_max11_pattern01_d20305_d205_d.__stringMin11Max11Pattern01D20305D205D"
    ]
    """Optional. Specify when the motion overlay ends. Use timecode format (HH:MM:SS:FF or HH:MM:SS;FF), on the same timeline as Start time. The overlay appears on frames before the end time and doesn't appear on the frame at the end time. If you specify a Start time, the end time must be later than the Start time on the same day; to continue past midnight, use Duration instead. You can specify End time or Duration, but not both. When you specify neither, the overlay continues until the end of your video, or until the end of the motion graphic when Playback is set to Once. As with Start time, when your job has multiple inputs, End time applies to the timecode of each input."""
    framerate: NotRequired[
        "capo_mediaconvert.types.motion_image_insertion_framerate.MotionImageInsertionFramerate"
    ]
    """If your motion graphic asset is a .mov file, keep this setting unspecified. If your motion graphic asset is a series of .png files, specify the frame rate of the overlay in frames per second, as a fraction. For example, specify 24 fps as 24/1. Make sure that the number of images in your series matches the frame rate and your intended overlay duration. For example, if you want a 30-second overlay at 30 fps, you should have 900 .png images. This overlay frame rate doesn't need to match the frame rate of the underlying video."""
    input: NotRequired[
        "capo_mediaconvert.types.__string_min14_pattern_s3_mov09_png_https_mov09_png.__stringMin14PatternS3Mov09PngHttpsMov09Png"
    ]
    """Specify the .mov file or series of .png files that you want to overlay on your video. For .png files, provide the file name of the first file in the series. Make sure that the names of the .png files end with sequential numbers that specify the order that they are played in. For example, overlay_000.png, overlay_001.png, overlay_002.png, and so on. The sequence must start at zero, and each image file name must have the same number of digits. Pad your initial file names with enough zeros to complete the sequence. For example, if the first image is overlay_0.png, there can be only 10 images in the sequence, with the last image being overlay_9.png. But if the first image is overlay_00.png, there can be 100 images in the sequence."""
    insertion_mode: NotRequired[
        "capo_mediaconvert.types.motion_image_insertion_mode.MotionImageInsertionMode"
    ]
    """Choose the type of motion graphic asset that you are providing for your overlay. You can choose either a .mov file or a series of .png files."""
    offset: NotRequired[
        "capo_mediaconvert.types.motion_image_insertion_offset.MotionImageInsertionOffset"
    ]
    """Use Offset to specify the placement of your motion graphic overlay on the video frame. Specify in pixels, from the upper-left corner of the frame. If you don't specify an offset, the service scales your overlay to the full size of the frame. Otherwise, the service inserts the overlay at its native resolution and scales the size up or down with any video scaling."""
    playback: NotRequired[
        "capo_mediaconvert.types.motion_image_playback.MotionImagePlayback"
    ]
    """Specify whether your motion graphic overlay repeats on a loop or plays only once."""
    start_time: NotRequired[
        "capo_mediaconvert.types.__string_min11_max11_pattern01_d20305_d205_d.__stringMin11Max11Pattern01D20305D205D"
    ]
    """Specify when the motion overlay begins. Use timecode format (HH:MM:SS:FF or HH:MM:SS;FF). Make sure that the timecode you provide here takes into account how you have set up your timecode configuration under both job settings and input settings. The simplest way to do that is to set both to start at 0. If you need to set up your job to follow timecodes embedded in your source that don't start at zero, make sure that you specify a start time that is after the first embedded timecode. For more information, see https://docs.aws.amazon.com/mediaconvert/latest/ug/setting-up-timecode.html"""


# --- restJson1 ser/de ---
def _serialize_json(value: MotionImageInserter) -> dict:
    out: dict = {}
    if "duration" in value:
        out["duration"] = value["duration"]
    if "end_time" in value:
        out["endTime"] = value["end_time"]
    if "framerate" in value:
        import capo_mediaconvert.types.motion_image_insertion_framerate

        out["framerate"] = (
            capo_mediaconvert.types.motion_image_insertion_framerate._serialize_json(
                value["framerate"]
            )
        )
    if "input" in value:
        out["input"] = value["input"]
    if "insertion_mode" in value:
        import capo_mediaconvert.types.motion_image_insertion_mode

        out["insertionMode"] = (
            capo_mediaconvert.types.motion_image_insertion_mode._serialize_json(
                value["insertion_mode"]
            )
        )
    if "offset" in value:
        import capo_mediaconvert.types.motion_image_insertion_offset

        out["offset"] = (
            capo_mediaconvert.types.motion_image_insertion_offset._serialize_json(
                value["offset"]
            )
        )
    if "playback" in value:
        import capo_mediaconvert.types.motion_image_playback

        out["playback"] = capo_mediaconvert.types.motion_image_playback._serialize_json(
            value["playback"]
        )
    if "start_time" in value:
        out["startTime"] = value["start_time"]
    return out


def _deserialize_json(data: dict) -> MotionImageInserter:
    out: MotionImageInserter = {}  # type: ignore[typeddict-item]
    if data.get("duration") is not None:
        out["duration"] = data["duration"]
    if data.get("endTime") is not None:
        out["end_time"] = data["endTime"]
    if data.get("framerate") is not None:
        import capo_mediaconvert.types.motion_image_insertion_framerate

        out["framerate"] = (
            capo_mediaconvert.types.motion_image_insertion_framerate._deserialize_json(
                data["framerate"]
            )
        )
    if data.get("input") is not None:
        out["input"] = data["input"]
    if data.get("insertionMode") is not None:
        import capo_mediaconvert.types.motion_image_insertion_mode

        out["insertion_mode"] = (
            capo_mediaconvert.types.motion_image_insertion_mode._deserialize_json(
                data["insertionMode"]
            )
        )
    if data.get("offset") is not None:
        import capo_mediaconvert.types.motion_image_insertion_offset

        out["offset"] = (
            capo_mediaconvert.types.motion_image_insertion_offset._deserialize_json(
                data["offset"]
            )
        )
    if data.get("playback") is not None:
        import capo_mediaconvert.types.motion_image_playback

        out["playback"] = (
            capo_mediaconvert.types.motion_image_playback._deserialize_json(
                data["playback"]
            )
        )
    if data.get("startTime") is not None:
        out["start_time"] = data["startTime"]
    return out
