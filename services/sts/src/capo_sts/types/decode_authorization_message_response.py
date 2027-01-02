"""Generated from Smithy shape ``com.amazonaws.sts#DecodeAuthorizationMessageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_sts._protocol.xml import Element

if TYPE_CHECKING:
    import capo_sts.types.decoded_message_type


class DecodeAuthorizationMessageResponse(TypedDict, closed=True):
    decoded_message: NotRequired[
        "capo_sts.types.decoded_message_type.decodedMessageType"
    ]
    """<p>The API returns a response with the decoded message.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DecodeAuthorizationMessageResponse:
    out: DecodeAuthorizationMessageResponse = {}  # type: ignore[typeddict-item]
    child_decoded_message = el.find("DecodedMessage")
    if child_decoded_message is not None:
        out["decoded_message"] = str(child_decoded_message.text or "")
    return out
