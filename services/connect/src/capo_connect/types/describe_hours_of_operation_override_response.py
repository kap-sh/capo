"""Generated from Smithy shape ``com.amazonaws.connect#DescribeHoursOfOperationOverrideResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.hours_of_operation_override


class DescribeHoursOfOperationOverrideResponse(TypedDict, closed=True):
    hours_of_operation_override: NotRequired[
        "capo_connect.types.hours_of_operation_override.HoursOfOperationOverride"
    ]
    """<p>Information about the hours of operations override. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeHoursOfOperationOverrideResponse:
    out: DescribeHoursOfOperationOverrideResponse = {}  # type: ignore[typeddict-item]
    if data.get("HoursOfOperationOverride") is not None:
        import capo_connect.types.hours_of_operation_override

        out["hours_of_operation_override"] = (
            capo_connect.types.hours_of_operation_override._deserialize_json(
                data["HoursOfOperationOverride"]
            )
        )
    return out
