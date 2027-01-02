"""Generated from Smithy shape ``com.amazonaws.ses#Content``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ses.types.charset
    import capo_ses.types.message_data


class Content(TypedDict, closed=True):
    data: "capo_ses.types.message_data.MessageData"
    """<p>The textual data of the content.</p>"""
    charset: NotRequired["capo_ses.types.charset.Charset"]
    """<p>The character set of the content.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(value: Content, pairs: list[tuple[str, str]], prefix: str) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}Data", str(value["data"])))
    if "charset" in value:
        pairs.append((f"{key_prefix}Charset", str(value["charset"])))
