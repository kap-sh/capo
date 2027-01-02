"""Generated from Smithy shape ``com.amazonaws.backupsearch#Results``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_backupsearch.types.result_item

Results: TypeAlias = list["capo_backupsearch.types.result_item.ResultItem"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Results:
    import capo_backupsearch.types.result_item

    out: Results = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backupsearch.types.result_item._deserialize_json(item))
    return out


def _redact_sensitive(value: Results) -> list[Any]:
    import capo_backupsearch.types.result_item

    return [
        capo_backupsearch.types.result_item._redact_sensitive(item) for item in value
    ]
