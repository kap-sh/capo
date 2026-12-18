"""Generated from Smithy shape ``com.amazonaws.lambda#DeleteEventSourceMappingRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.uuid_string


class DeleteEventSourceMappingRequest(TypedDict, closed=True):
    uuid: "capo_lambda.types.uuid_string.UUIDString"
    """<p>The identifier of the event source mapping.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteEventSourceMappingRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteEventSourceMappingRequest:
    out: DeleteEventSourceMappingRequest = {}  # type: ignore[typeddict-item]
    if data.get("UUID") is not None:
        out["uuid"] = data["UUID"]
    else:
        out["uuid"] = ""
    return out
