"""Generated from Smithy shape ``com.amazonaws.connect#CreateHoursOfOperationOverrideResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.hours_of_operation_override_id


class CreateHoursOfOperationOverrideResponse(TypedDict, closed=True):
    hours_of_operation_override_id: NotRequired[
        "capo_connect.types.hours_of_operation_override_id.HoursOfOperationOverrideId"
    ]
    """<p>The identifier for the hours of operation override.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateHoursOfOperationOverrideResponse:
    out: CreateHoursOfOperationOverrideResponse = {}  # type: ignore[typeddict-item]
    if data.get("HoursOfOperationOverrideId") is not None:
        out["hours_of_operation_override_id"] = data["HoursOfOperationOverrideId"]
    return out
