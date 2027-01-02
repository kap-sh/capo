"""Generated from Smithy shape ``com.amazonaws.connect#DescribeHoursOfOperationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.hours_of_operation


class DescribeHoursOfOperationResponse(TypedDict, closed=True):
    hours_of_operation: NotRequired[
        "capo_connect.types.hours_of_operation.HoursOfOperation"
    ]
    """<p>The hours of operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeHoursOfOperationResponse:
    out: DescribeHoursOfOperationResponse = {}  # type: ignore[typeddict-item]
    if data.get("HoursOfOperation") is not None:
        import capo_connect.types.hours_of_operation

        out["hours_of_operation"] = (
            capo_connect.types.hours_of_operation._deserialize_json(
                data["HoursOfOperation"]
            )
        )
    return out
