"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#WebhookSignedMessageComposition``."""

from typing import Literal, TypeAlias, cast

"""<p>How the provider assembles the message it signs from the request.</p> <ul> <li> <p>BODY - The request body alone. BODY provides no replay protection.</p> </li> <li> <p>TIMESTAMP_DOT_BODY - &lt;timestamp&gt;.&lt;body&gt;. Requires TimestampHttpHeader.</p> </li> <li> <p>MESSAGE_ID_DOT_TIMESTAMP_DOT_BODY - &lt;messageId&gt;.&lt;timestamp&gt;.&lt;body&gt;, as in the Standard Webhooks specification. Requires TimestampHttpHeader and MessageIdHttpHeader.</p> </li> </ul>"""
WebhookSignedMessageComposition: TypeAlias = Literal[
    "BODY",
    "TIMESTAMP_DOT_BODY",
    "MESSAGE_ID_DOT_TIMESTAMP_DOT_BODY",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: WebhookSignedMessageComposition) -> str:
    return value


def _deserialize_cbor(data: str) -> WebhookSignedMessageComposition:
    return cast(WebhookSignedMessageComposition, data)
