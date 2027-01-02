"""Generated from Smithy shape ``com.amazonaws.lambda#GetEventSourceMappingRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.uuid_string


class GetEventSourceMappingRequest(TypedDict, closed=True):
    uuid: "capo_lambda.types.uuid_string.UUIDString"
    """<p>The identifier of the event source mapping.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetEventSourceMappingRequest) -> dict:
    out: dict = {}
    return out
