"""Generated from Smithy shape ``com.amazonaws.pricingplanmanager#ScheduledChange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_pricing_plan_manager.types.scheduled_change_type


class ScheduledChange(TypedDict, closed=True):
    change_type: (
        "capo_pricing_plan_manager.types.scheduled_change_type.ScheduledChangeType"
    )
    """<p>The type of pending change. Possible values are <code>DOWNGRADE</code> (a tier change to a lower level) and <code>CANCELLATION</code> (subscription termination).</p>"""
    effective_date: NotRequired["datetime.datetime"]
    """<p>The date and time when the change takes effect, in ISO 8601 format. This value is populated after the change is confirmed by the billing system.</p>"""
    plan_tier: NotRequired["str"]
    """<p>For downgrades, the tier level that the subscription will change to. Not present for cancellations.</p>"""
    usage_level: NotRequired["str"]
    """<p>For downgrades, the target usage level after the change takes effect.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ScheduledChange:
    out: ScheduledChange = {}  # type: ignore[typeddict-item]
    if data.get("changeType") is not None:
        import capo_pricing_plan_manager.types.scheduled_change_type

        out["change_type"] = (
            capo_pricing_plan_manager.types.scheduled_change_type._deserialize_json(
                data["changeType"]
            )
        )
    else:
        import typing

        out["change_type"] = typing.cast(
            "capo_pricing_plan_manager.types.scheduled_change_type.ScheduledChangeType",
            "",
        )
    if data.get("effectiveDate") is not None:
        import datetime

        out["effective_date"] = datetime.datetime.fromisoformat(
            data["effectiveDate"].replace("Z", "+00:00")
        )
    if data.get("planTier") is not None:
        out["plan_tier"] = data["planTier"]
    if data.get("usageLevel") is not None:
        out["usage_level"] = data["usageLevel"]
    return out
