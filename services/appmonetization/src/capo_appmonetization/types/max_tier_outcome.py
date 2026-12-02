"""Generated from Smithy shape ``com.amazonaws.appmonetization#MaxTierOutcome``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.max_tier_status
    import capo_appmonetization.types.price


class MaxTierOutcome(TypedDict, closed=True):
    status: "capo_appmonetization.types.max_tier_status.MaxTierStatus"
    """Whether a Max plan is included, and why."""
    price: NotRequired["capo_appmonetization.types.price.Price"]
    """The Max plan's price."""


# --- restJson1 ser/de ---
def serialize_json(value: MaxTierOutcome) -> dict:
    out: dict = {}
    import capo_appmonetization.types.max_tier_status

    out["status"] = capo_appmonetization.types.max_tier_status.serialize_json(
        value["status"]
    )
    if "price" in value:
        import capo_appmonetization.types.price

        out["price"] = capo_appmonetization.types.price.serialize_json(value["price"])
    return out


def deserialize_json(data: dict) -> MaxTierOutcome:
    out: MaxTierOutcome = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_appmonetization.types.max_tier_status

        out["status"] = capo_appmonetization.types.max_tier_status.deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_appmonetization.types.max_tier_status.MaxTierStatus", ""
        )
    if data.get("price") is not None:
        import capo_appmonetization.types.price

        out["price"] = capo_appmonetization.types.price.deserialize_json(data["price"])
    return out
