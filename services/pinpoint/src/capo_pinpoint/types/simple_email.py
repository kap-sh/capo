"""Generated from Smithy shape ``com.amazonaws.pinpoint#SimpleEmail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.list_of_message_header
    import capo_pinpoint.types.simple_email_part


class SimpleEmail(TypedDict, closed=True):
    html_part: NotRequired["capo_pinpoint.types.simple_email_part.SimpleEmailPart"]
    """<p>The body of the email message, in HTML format. We recommend using HTML format for email clients that render HTML content. You can include links, formatted text, and more in an HTML message.</p>"""
    subject: NotRequired["capo_pinpoint.types.simple_email_part.SimpleEmailPart"]
    """<p>The subject line, or title, of the email.</p>"""
    text_part: NotRequired["capo_pinpoint.types.simple_email_part.SimpleEmailPart"]
    """<p>The body of the email message, in plain text format. We recommend using plain text format for email clients that don't render HTML content and clients that are connected to high-latency networks, such as mobile devices.</p>"""
    headers: NotRequired[
        "capo_pinpoint.types.list_of_message_header.ListOfMessageHeader"
    ]
    """<p>The list of MessageHeaders for the email. You can have up to 15 Headers.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SimpleEmail) -> dict:
    out: dict = {}
    if "html_part" in value:
        import capo_pinpoint.types.simple_email_part

        out["HtmlPart"] = capo_pinpoint.types.simple_email_part._serialize_json(
            value["html_part"]
        )
    if "subject" in value:
        import capo_pinpoint.types.simple_email_part

        out["Subject"] = capo_pinpoint.types.simple_email_part._serialize_json(
            value["subject"]
        )
    if "text_part" in value:
        import capo_pinpoint.types.simple_email_part

        out["TextPart"] = capo_pinpoint.types.simple_email_part._serialize_json(
            value["text_part"]
        )
    if "headers" in value:
        import capo_pinpoint.types.list_of_message_header

        out["Headers"] = capo_pinpoint.types.list_of_message_header._serialize_json(
            value["headers"]
        )
    return out
