"""Generated from Smithy shape ``com.amazonaws.lambda#InvokeAsyncResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.http_status


class InvokeAsyncResponse(TypedDict, closed=True):
    status: "capo_lambda.types.http_status.HttpStatus"
    """<p>The status code.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InvokeAsyncResponse:
    out: InvokeAsyncResponse = {}  # type: ignore[typeddict-item]
    return out
