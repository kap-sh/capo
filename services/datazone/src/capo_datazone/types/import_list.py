"""Generated from Smithy shape ``com.amazonaws.datazone#ImportList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.import_

ImportList: TypeAlias = list["capo_datazone.types.import_.Import"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ImportList:
    import capo_datazone.types.import_

    out: ImportList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.import_._deserialize_json(item))
    return out


def _redact_sensitive(value: ImportList) -> list[Any]:
    import capo_datazone.types.import_

    return [capo_datazone.types.import_._redact_sensitive(item) for item in value]
