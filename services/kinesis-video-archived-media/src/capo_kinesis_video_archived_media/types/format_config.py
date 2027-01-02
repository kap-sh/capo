"""Generated from Smithy shape ``com.amazonaws.kinesisvideoarchivedmedia#FormatConfig``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_video_archived_media.types.format_config_key
    import capo_kinesis_video_archived_media.types.format_config_value

FormatConfig: TypeAlias = dict[
    "capo_kinesis_video_archived_media.types.format_config_key.FormatConfigKey",
    "capo_kinesis_video_archived_media.types.format_config_value.FormatConfigValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: FormatConfig) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_kinesis_video_archived_media.types.format_config_key

        out[
            capo_kinesis_video_archived_media.types.format_config_key._serialize_json(
                key
            )
        ] = value
    return out
