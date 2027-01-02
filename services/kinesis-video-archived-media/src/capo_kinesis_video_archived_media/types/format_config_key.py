"""Generated from Smithy shape ``com.amazonaws.kinesisvideoarchivedmedia#FormatConfigKey``."""

from typing import Literal, TypeAlias

FormatConfigKey: TypeAlias = Literal["JPEGQuality",]


# --- restJson1 ser/de ---
def _serialize_json(value: FormatConfigKey) -> str:
    return value
