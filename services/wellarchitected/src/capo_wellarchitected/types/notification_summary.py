"""Generated from Smithy shape ``com.amazonaws.wellarchitected#NotificationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.lens_upgrade_summary
    import capo_wellarchitected.types.notification_type


class NotificationSummary(TypedDict, closed=True):
    type: NotRequired["capo_wellarchitected.types.notification_type.NotificationType"]
    """<p>The type of notification.</p>"""
    lens_upgrade_summary: NotRequired[
        "capo_wellarchitected.types.lens_upgrade_summary.LensUpgradeSummary"
    ]
    """<p>Summary of lens upgrade.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NotificationSummary:
    out: NotificationSummary = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_wellarchitected.types.notification_type

        out["type"] = capo_wellarchitected.types.notification_type._deserialize_json(
            data["Type"]
        )
    if data.get("LensUpgradeSummary") is not None:
        import capo_wellarchitected.types.lens_upgrade_summary

        out["lens_upgrade_summary"] = (
            capo_wellarchitected.types.lens_upgrade_summary._deserialize_json(
                data["LensUpgradeSummary"]
            )
        )
    return out
