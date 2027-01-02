"""Generated from Smithy shape ``com.amazonaws.qconnect#ListMessageTemplateVersionsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.message_template_version_summary_list
    import capo_qconnect.types.next_token


class ListMessageTemplateVersionsResponse(TypedDict, closed=True):
    message_template_version_summaries: "capo_qconnect.types.message_template_version_summary_list.MessageTemplateVersionSummaryList"
    """<p>Summary information about the versions of a message template.</p>"""
    next_token: NotRequired["capo_qconnect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListMessageTemplateVersionsResponse:
    out: ListMessageTemplateVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("messageTemplateVersionSummaries") is not None:
        import capo_qconnect.types.message_template_version_summary_list

        out["message_template_version_summaries"] = (
            capo_qconnect.types.message_template_version_summary_list._deserialize_json(
                data["messageTemplateVersionSummaries"]
            )
        )
    else:
        out["message_template_version_summaries"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def _redact_sensitive(value: ListMessageTemplateVersionsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "message_template_version_summaries" in value:
        import capo_qconnect.types.message_template_version_summary_list

        out["message_template_version_summaries"] = (
            capo_qconnect.types.message_template_version_summary_list._redact_sensitive(
                value["message_template_version_summaries"]
            )
        )
    return out
