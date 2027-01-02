"""Generated from Smithy shape ``com.amazonaws.connect#CreateHoursOfOperationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.hours_of_operation_id


class CreateHoursOfOperationResponse(TypedDict, closed=True):
    hours_of_operation_id: NotRequired[
        "capo_connect.types.hours_of_operation_id.HoursOfOperationId"
    ]
    """<p>The identifier for the hours of operation.</p>"""
    hours_of_operation_arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) for the hours of operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateHoursOfOperationResponse:
    out: CreateHoursOfOperationResponse = {}  # type: ignore[typeddict-item]
    if data.get("HoursOfOperationId") is not None:
        out["hours_of_operation_id"] = data["HoursOfOperationId"]
    if data.get("HoursOfOperationArn") is not None:
        out["hours_of_operation_arn"] = data["HoursOfOperationArn"]
    return out
