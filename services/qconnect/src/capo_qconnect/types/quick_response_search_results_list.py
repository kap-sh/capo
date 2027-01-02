"""Generated from Smithy shape ``com.amazonaws.qconnect#QuickResponseSearchResultsList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.quick_response_search_result_data

QuickResponseSearchResultsList: TypeAlias = list[
    "capo_qconnect.types.quick_response_search_result_data.QuickResponseSearchResultData"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> QuickResponseSearchResultsList:
    import capo_qconnect.types.quick_response_search_result_data

    out: QuickResponseSearchResultsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_qconnect.types.quick_response_search_result_data._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: QuickResponseSearchResultsList) -> list[Any]:
    import capo_qconnect.types.quick_response_search_result_data

    return [
        capo_qconnect.types.quick_response_search_result_data._redact_sensitive(item)
        for item in value
    ]
