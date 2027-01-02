"""Generated from Smithy shape ``com.amazonaws.pinpoint#DeleteEndpointRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string


class DeleteEndpointRequest(TypedDict, closed=True):
    application_id: "capo_pinpoint.types.__string.__string"
    """<p>The unique identifier for the application. This identifier is displayed as the <b>Project ID</b> on the Amazon Pinpoint console.</p>"""
    endpoint_id: "capo_pinpoint.types.__string.__string"
    """<p>The case insensitive unique identifier for the endpoint. The identifier can't contain <code>$</code>, <code>{</code> or <code>}</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteEndpointRequest) -> dict:
    out: dict = {}
    return out
