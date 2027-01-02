"""Generated from Smithy shape ``com.amazonaws.qconnect#QueryResultsList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.result_data

QueryResultsList: TypeAlias = list["capo_qconnect.types.result_data.ResultData"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> QueryResultsList:
    import capo_qconnect.types.result_data

    out: QueryResultsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qconnect.types.result_data._deserialize_json(item))
    return out


def _redact_sensitive(value: QueryResultsList) -> list[Any]:
    import capo_qconnect.types.result_data

    return [capo_qconnect.types.result_data._redact_sensitive(item) for item in value]
