"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#DescribeMediaStorageConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video.types.media_storage_configuration


class DescribeMediaStorageConfigurationOutput(TypedDict, closed=True):
    media_storage_configuration: NotRequired[
        "capo_kinesis_video.types.media_storage_configuration.MediaStorageConfiguration"
    ]
    """<p>A structure that encapsulates, or contains, the media storage configuration properties.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeMediaStorageConfigurationOutput:
    out: DescribeMediaStorageConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("MediaStorageConfiguration") is not None:
        import capo_kinesis_video.types.media_storage_configuration

        out["media_storage_configuration"] = (
            capo_kinesis_video.types.media_storage_configuration._deserialize_json(
                data["MediaStorageConfiguration"]
            )
        )
    return out
