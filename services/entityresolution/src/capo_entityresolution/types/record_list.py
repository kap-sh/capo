"""Generated from Smithy shape ``com.amazonaws.entityresolution#RecordList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_entityresolution.types.record

RecordList: TypeAlias = list["capo_entityresolution.types.record.Record"]


# --- restJson1 ser/de ---
def _serialize_json(value: RecordList) -> list:
    import capo_entityresolution.types.record

    out: list = []
    for item in value:
        out.append(capo_entityresolution.types.record._serialize_json(item))
    return out


def _redact_sensitive(value: RecordList) -> list[Any]:
    import capo_entityresolution.types.record

    return [
        capo_entityresolution.types.record._redact_sensitive(item) for item in value
    ]
