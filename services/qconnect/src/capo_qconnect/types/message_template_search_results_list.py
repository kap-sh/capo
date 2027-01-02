"""Generated from Smithy shape ``com.amazonaws.qconnect#MessageTemplateSearchResultsList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.message_template_search_result_data

MessageTemplateSearchResultsList: TypeAlias = list[
    "capo_qconnect.types.message_template_search_result_data.MessageTemplateSearchResultData"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MessageTemplateSearchResultsList:
    import capo_qconnect.types.message_template_search_result_data

    out: MessageTemplateSearchResultsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_qconnect.types.message_template_search_result_data._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: MessageTemplateSearchResultsList) -> list[Any]:
    import capo_qconnect.types.message_template_search_result_data

    return [
        capo_qconnect.types.message_template_search_result_data._redact_sensitive(item)
        for item in value
    ]
