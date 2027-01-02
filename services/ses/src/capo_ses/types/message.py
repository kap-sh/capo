"""Generated from Smithy shape ``com.amazonaws.ses#Message``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ses.types.body
    import capo_ses.types.content


class Message(TypedDict, closed=True):
    subject: "capo_ses.types.content.Content"
    """<p>The subject of the message: A short summary of the content, which appears in the recipient's inbox.</p>"""
    body: "capo_ses.types.body.Body"
    """<p>The message body.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(value: Message, pairs: list[tuple[str, str]], prefix: str) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    import capo_ses.types.content

    capo_ses.types.content._serialize_query(
        value["subject"], pairs, f"{key_prefix}Subject"
    )
    import capo_ses.types.body

    capo_ses.types.body._serialize_query(value["body"], pairs, f"{key_prefix}Body")
