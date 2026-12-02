"""Generated from Smithy shape ``com.amazonaws.acm#InventoryTierScheduledChange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_acm.types.inventory_tier


class InventoryTierScheduledChange(TypedDict, closed=True):
    tier: NotRequired["capo_acm.types.inventory_tier.InventoryTier"]
    """The lower plan that takes effect. Absent when the plan ends with no plan to follow."""
    effective_at: "datetime.datetime"
    """When the change takes effect."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: InventoryTierScheduledChange) -> dict:
    out: dict = {}
    if "tier" in value:
        import capo_acm.types.inventory_tier

        out["Tier"] = capo_acm.types.inventory_tier.serialize_aws_json_1_1(
            value["tier"]
        )
    import capo_acm.types._prelude.timestamp

    out["EffectiveAt"] = capo_acm.types._prelude.timestamp.serialize_aws_json_1_1(
        value["effective_at"]
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> InventoryTierScheduledChange:
    out: InventoryTierScheduledChange = {}  # type: ignore[typeddict-item]
    if data.get("Tier") is not None:
        import capo_acm.types.inventory_tier

        out["tier"] = capo_acm.types.inventory_tier.deserialize_aws_json_1_1(
            data["Tier"]
        )
    if data.get("EffectiveAt") is not None:
        import capo_acm.types._prelude.timestamp

        out["effective_at"] = (
            capo_acm.types._prelude.timestamp.deserialize_aws_json_1_1(
                data["EffectiveAt"]
            )
        )
    else:
        import datetime

        out["effective_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    return out
