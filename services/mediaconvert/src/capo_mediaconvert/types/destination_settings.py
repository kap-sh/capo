"""Generated from Smithy shape ``com.amazonaws.mediaconvert#DestinationSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.s3_destination_settings


class DestinationSettings(TypedDict, closed=True):
    s3_settings: NotRequired[
        "capo_mediaconvert.types.s3_destination_settings.S3DestinationSettings"
    ]
    """Settings associated with S3 destination"""


# --- restJson1 ser/de ---
def _serialize_json(value: DestinationSettings) -> dict:
    out: dict = {}
    if "s3_settings" in value:
        import capo_mediaconvert.types.s3_destination_settings

        out["s3Settings"] = (
            capo_mediaconvert.types.s3_destination_settings._serialize_json(
                value["s3_settings"]
            )
        )
    return out


def _deserialize_json(data: dict) -> DestinationSettings:
    out: DestinationSettings = {}  # type: ignore[typeddict-item]
    if data.get("s3Settings") is not None:
        import capo_mediaconvert.types.s3_destination_settings

        out["s3_settings"] = (
            capo_mediaconvert.types.s3_destination_settings._deserialize_json(
                data["s3Settings"]
            )
        )
    return out
