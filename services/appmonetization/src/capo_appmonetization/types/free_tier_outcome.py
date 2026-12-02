"""Generated from Smithy shape ``com.amazonaws.appmonetization#FreeTierOutcome``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.fraction
    import capo_appmonetization.types.free_tier_status
    import capo_appmonetization.types.free_tier_status_source
    import capo_appmonetization.types.modeled_count
    import capo_appmonetization.types.price
    import capo_appmonetization.types.trial_days


class FreeTierOutcome(TypedDict, closed=True):
    status: "capo_appmonetization.types.free_tier_status.FreeTierStatus"
    """Whether a Free plan is included, or what is suggested instead."""
    status_source: NotRequired[
        "capo_appmonetization.types.free_tier_status_source.FreeTierStatusSource"
    ]
    """Whether `status` follows the request's `planOptions.freeTierInclusion` or the segment's default."""
    trial_days: NotRequired["capo_appmonetization.types.trial_days.TrialDays"]
    """Length of the suggested free trial. TRIAL_SUGGESTED only."""
    free_users: NotRequired["capo_appmonetization.types.modeled_count.ModeledCount"]
    """Modeled number of free users, as a whole number. INCLUDED, or NOT_INCLUDED with what a Free plan would cost."""
    conversion: NotRequired["capo_appmonetization.types.fraction.Fraction"]
    """Modeled share of free users who convert to the paid plan. Not returned."""
    monthly_cost: NotRequired["capo_appmonetization.types.price.Price"]
    """Monthly cost of serving the free users: for INCLUDED, the Free plan's cost; for TRIAL_SUGGESTED and NOT_INCLUDED, what a Free plan at the default quota would cost. Up to 4 decimal places."""


# --- restJson1 ser/de ---
def serialize_json(value: FreeTierOutcome) -> dict:
    out: dict = {}
    import capo_appmonetization.types.free_tier_status

    out["status"] = capo_appmonetization.types.free_tier_status.serialize_json(
        value["status"]
    )
    if "status_source" in value:
        import capo_appmonetization.types.free_tier_status_source

        out["statusSource"] = (
            capo_appmonetization.types.free_tier_status_source.serialize_json(
                value["status_source"]
            )
        )
    if "trial_days" in value:
        out["trialDays"] = value["trial_days"]
    if "free_users" in value:
        out["freeUsers"] = (
            "NaN"
            if value["free_users"] != value["free_users"]
            else "Infinity"
            if value["free_users"] == float("inf")
            else "-Infinity"
            if value["free_users"] == float("-inf")
            else value["free_users"]
        )
    if "conversion" in value:
        out["conversion"] = (
            "NaN"
            if value["conversion"] != value["conversion"]
            else "Infinity"
            if value["conversion"] == float("inf")
            else "-Infinity"
            if value["conversion"] == float("-inf")
            else value["conversion"]
        )
    if "monthly_cost" in value:
        import capo_appmonetization.types.price

        out["monthlyCost"] = capo_appmonetization.types.price.serialize_json(
            value["monthly_cost"]
        )
    return out


def deserialize_json(data: dict) -> FreeTierOutcome:
    out: FreeTierOutcome = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_appmonetization.types.free_tier_status

        out["status"] = capo_appmonetization.types.free_tier_status.deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_appmonetization.types.free_tier_status.FreeTierStatus", ""
        )
    if data.get("statusSource") is not None:
        import capo_appmonetization.types.free_tier_status_source

        out["status_source"] = (
            capo_appmonetization.types.free_tier_status_source.deserialize_json(
                data["statusSource"]
            )
        )
    if data.get("trialDays") is not None:
        out["trial_days"] = data["trialDays"]
    if data.get("freeUsers") is not None:
        out["free_users"] = float(data["freeUsers"])
    if data.get("conversion") is not None:
        out["conversion"] = float(data["conversion"])
    if data.get("monthlyCost") is not None:
        import capo_appmonetization.types.price

        out["monthly_cost"] = capo_appmonetization.types.price.deserialize_json(
            data["monthlyCost"]
        )
    return out
