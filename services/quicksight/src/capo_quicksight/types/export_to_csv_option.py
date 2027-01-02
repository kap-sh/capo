"""Generated from Smithy shape ``com.amazonaws.quicksight#ExportToCSVOption``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.dashboard_behavior


class ExportToCSVOption(TypedDict, closed=True):
    availability_status: NotRequired[
        "capo_quicksight.types.dashboard_behavior.DashboardBehavior"
    ]
    """<p>Availability status.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ExportToCSVOption) -> dict:
    out: dict = {}
    if "availability_status" in value:
        import capo_quicksight.types.dashboard_behavior

        out["AvailabilityStatus"] = (
            capo_quicksight.types.dashboard_behavior._serialize_json(
                value["availability_status"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ExportToCSVOption:
    out: ExportToCSVOption = {}  # type: ignore[typeddict-item]
    if data.get("AvailabilityStatus") is not None:
        import capo_quicksight.types.dashboard_behavior

        out["availability_status"] = (
            capo_quicksight.types.dashboard_behavior._deserialize_json(
                data["AvailabilityStatus"]
            )
        )
    return out
