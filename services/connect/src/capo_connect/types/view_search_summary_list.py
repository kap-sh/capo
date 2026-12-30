"""Generated from Smithy shape ``com.amazonaws.connect#ViewSearchSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.view

ViewSearchSummaryList: TypeAlias = list["capo_connect.types.view.View"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ViewSearchSummaryList:
    import capo_connect.types.view

    out: ViewSearchSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.view.deserialize_json(item))
    return out


def redact_sensitive(value: ViewSearchSummaryList) -> list[Any]:
    import capo_connect.types.view

    return [capo_connect.types.view.redact_sensitive(item) for item in value]
