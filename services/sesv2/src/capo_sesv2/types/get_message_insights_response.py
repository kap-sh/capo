"""Generated from Smithy shape ``com.amazonaws.sesv2#GetMessageInsightsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.email_insights_list
    import capo_sesv2.types.email_subject
    import capo_sesv2.types.insights_email_address
    import capo_sesv2.types.message_tag_list
    import capo_sesv2.types.outbound_message_id


class GetMessageInsightsResponse(TypedDict, closed=True):
    message_id: NotRequired["capo_sesv2.types.outbound_message_id.OutboundMessageId"]
    """<p>A unique identifier for the message.</p>"""
    from_email_address: NotRequired[
        "capo_sesv2.types.insights_email_address.InsightsEmailAddress"
    ]
    """<p>The from address used to send the message.</p>"""
    subject: NotRequired["capo_sesv2.types.email_subject.EmailSubject"]
    """<p>The subject line of the message.</p>"""
    email_tags: NotRequired["capo_sesv2.types.message_tag_list.MessageTagList"]
    """<p> A list of tags, in the form of name/value pairs, that were applied to the email you sent, along with Amazon SES <a href="https://docs.aws.amazon.com/ses/latest/dg/monitor-using-event-publishing.html">Auto-Tags</a>. </p>"""
    insights: NotRequired["capo_sesv2.types.email_insights_list.EmailInsightsList"]
    """<p>A set of insights associated with the message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetMessageInsightsResponse:
    out: GetMessageInsightsResponse = {}  # type: ignore[typeddict-item]
    if data.get("MessageId") is not None:
        out["message_id"] = data["MessageId"]
    if data.get("FromEmailAddress") is not None:
        out["from_email_address"] = data["FromEmailAddress"]
    if data.get("Subject") is not None:
        out["subject"] = data["Subject"]
    if data.get("EmailTags") is not None:
        import capo_sesv2.types.message_tag_list

        out["email_tags"] = capo_sesv2.types.message_tag_list._deserialize_json(
            data["EmailTags"]
        )
    if data.get("Insights") is not None:
        import capo_sesv2.types.email_insights_list

        out["insights"] = capo_sesv2.types.email_insights_list._deserialize_json(
            data["Insights"]
        )
    return out


def _redact_sensitive(value: GetMessageInsightsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "from_email_address" in value:
        out["from_email_address"] = "*** Sensitive Data Redacted ***"
    if "subject" in value:
        out["subject"] = "*** Sensitive Data Redacted ***"
    if "insights" in value:
        import capo_sesv2.types.email_insights_list

        out["insights"] = capo_sesv2.types.email_insights_list._redact_sensitive(
            value["insights"]
        )
    return out
