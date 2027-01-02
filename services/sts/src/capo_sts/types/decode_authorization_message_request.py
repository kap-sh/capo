"""Generated from Smithy shape ``com.amazonaws.sts#DecodeAuthorizationMessageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sts.types.encoded_message_type


class DecodeAuthorizationMessageRequest(TypedDict, closed=True):
    encoded_message: "capo_sts.types.encoded_message_type.encodedMessageType"
    """<p>The encoded message that was returned with the response.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DecodeAuthorizationMessageRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}EncodedMessage", str(value["encoded_message"])))
