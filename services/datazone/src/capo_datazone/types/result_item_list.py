"""Generated from Smithy shape ``com.amazonaws.datazone#ResultItemList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.result_item

ResultItemList: TypeAlias = list["capo_datazone.types.result_item.ResultItem"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResultItemList:
    import capo_datazone.types.result_item

    out: ResultItemList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.result_item._deserialize_json(item))
    return out


def _redact_sensitive(value: ResultItemList) -> list[Any]:
    import capo_datazone.types.result_item

    return [capo_datazone.types.result_item._redact_sensitive(item) for item in value]
