"""Generated from Smithy shape ``com.amazonaws.quicksight#TextBoxMenuOption``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.dashboard_behavior


class TextBoxMenuOption(TypedDict, closed=True):
    availability_status: NotRequired[
        "capo_quicksight.types.dashboard_behavior.DashboardBehavior"
    ]
    """<p>The availability status of the textbox menu. If the value of this property is set to <code>ENABLED</code>, dashboard readers can interact with the textbox menu.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TextBoxMenuOption) -> dict:
    out: dict = {}
    if "availability_status" in value:
        import capo_quicksight.types.dashboard_behavior

        out["AvailabilityStatus"] = (
            capo_quicksight.types.dashboard_behavior._serialize_json(
                value["availability_status"]
            )
        )
    return out


def _deserialize_json(data: dict) -> TextBoxMenuOption:
    out: TextBoxMenuOption = {}  # type: ignore[typeddict-item]
    if data.get("AvailabilityStatus") is not None:
        import capo_quicksight.types.dashboard_behavior

        out["availability_status"] = (
            capo_quicksight.types.dashboard_behavior._deserialize_json(
                data["AvailabilityStatus"]
            )
        )
    return out
