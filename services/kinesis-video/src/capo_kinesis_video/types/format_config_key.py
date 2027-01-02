"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#FormatConfigKey``."""

from typing import Literal, TypeAlias, cast

FormatConfigKey: TypeAlias = Literal["JPEGQuality",]


# --- restJson1 ser/de ---
def _serialize_json(value: FormatConfigKey) -> str:
    return value


def _deserialize_json(data: str) -> FormatConfigKey:
    return cast(FormatConfigKey, data)
