"""Generated from Smithy shape ``com.amazonaws.medialive#DeleteInputRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class DeleteInputRequest(TypedDict, closed=True):
    input_id: "capo_medialive.types.__string.__string"
    """Unique ID of the input"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteInputRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteInputRequest:
    out: DeleteInputRequest = {}  # type: ignore[typeddict-item]
    if data.get("InputId") is not None:
        out["input_id"] = data["InputId"]
    else:
        out["input_id"] = ""
    return out
