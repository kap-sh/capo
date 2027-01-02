"""Generated from Smithy shape ``com.amazonaws.controltower#GetLandingZoneOperationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_controltower.types.operation_identifier


class GetLandingZoneOperationInput(TypedDict, closed=True):
    operation_identifier: (
        "capo_controltower.types.operation_identifier.OperationIdentifier"
    )
    """<p>A unique identifier assigned to a landing zone operation.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetLandingZoneOperationInput) -> dict:
    out: dict = {}
    out["operationIdentifier"] = value["operation_identifier"]
    return out
