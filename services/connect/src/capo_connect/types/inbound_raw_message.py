"""Generated from Smithy shape ``com.amazonaws.connect#InboundRawMessage``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.body
    import capo_connect.types.email_headers
    import capo_connect.types.email_message_content_type
    import capo_connect.types.inbound_subject


class InboundRawMessage(TypedDict, closed=True):
    subject: "capo_connect.types.inbound_subject.InboundSubject"
    """<p>The email subject.</p>"""
    body: "capo_connect.types.body.Body"
    """<p>The email message body.</p>"""
    content_type: (
        "capo_connect.types.email_message_content_type.EmailMessageContentType"
    )
    """<p>Type of content, that is, <code>text/plain</code> or <code>text/html</code>.</p>"""
    headers: NotRequired["capo_connect.types.email_headers.EmailHeaders"]
    """<p>Headers present in inbound email.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: InboundRawMessage) -> dict:
    out: dict = {}
    out["Subject"] = value["subject"]
    out["Body"] = value["body"]
    out["ContentType"] = value["content_type"]
    if "headers" in value:
        import capo_connect.types.email_headers

        out["Headers"] = capo_connect.types.email_headers._serialize_json(
            value["headers"]
        )
    return out


def _redact_sensitive(value: InboundRawMessage) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "subject" in value:
        out["subject"] = "*** Sensitive Data Redacted ***"
    if "body" in value:
        out["body"] = "*** Sensitive Data Redacted ***"
    return out
