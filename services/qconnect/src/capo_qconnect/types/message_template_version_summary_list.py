"""Generated from Smithy shape ``com.amazonaws.qconnect#MessageTemplateVersionSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.message_template_version_summary

MessageTemplateVersionSummaryList: TypeAlias = list[
    "capo_qconnect.types.message_template_version_summary.MessageTemplateVersionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MessageTemplateVersionSummaryList:
    import capo_qconnect.types.message_template_version_summary

    out: MessageTemplateVersionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_qconnect.types.message_template_version_summary._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: MessageTemplateVersionSummaryList) -> list[Any]:
    import capo_qconnect.types.message_template_version_summary

    return [
        capo_qconnect.types.message_template_version_summary._redact_sensitive(item)
        for item in value
    ]
