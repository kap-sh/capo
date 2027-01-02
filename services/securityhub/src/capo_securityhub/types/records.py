"""Generated from Smithy shape ``com.amazonaws.securityhub#Records``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.record

Records: TypeAlias = list["capo_securityhub.types.record.Record"]


# --- restJson1 ser/de ---
def _serialize_json(value: Records) -> list:
    import capo_securityhub.types.record

    out: list = []
    for item in value:
        out.append(capo_securityhub.types.record._serialize_json(item))
    return out


def _deserialize_json(data: list) -> Records:
    import capo_securityhub.types.record

    out: Records = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.record._deserialize_json(item))
    return out
