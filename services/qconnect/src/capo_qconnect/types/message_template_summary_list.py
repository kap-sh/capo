"""Generated from Smithy shape ``com.amazonaws.qconnect#MessageTemplateSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.message_template_summary

MessageTemplateSummaryList: TypeAlias = list[
    "capo_qconnect.types.message_template_summary.MessageTemplateSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MessageTemplateSummaryList:
    import capo_qconnect.types.message_template_summary

    out: MessageTemplateSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qconnect.types.message_template_summary._deserialize_json(item))
    return out


def _redact_sensitive(value: MessageTemplateSummaryList) -> list[Any]:
    import capo_qconnect.types.message_template_summary

    return [
        capo_qconnect.types.message_template_summary._redact_sensitive(item)
        for item in value
    ]
