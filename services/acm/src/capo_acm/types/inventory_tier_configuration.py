"""Generated from Smithy shape ``com.amazonaws.acm#InventoryTierConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.inventory_tier
    import capo_acm.types.inventory_tier_scheduled_change
    import capo_acm.types.inventory_tier_status


class InventoryTierConfiguration(TypedDict, closed=True):
    tier: "capo_acm.types.inventory_tier.InventoryTier"
    """The plan in effect, or, while Status is PENDING, the plan being applied."""
    status: "capo_acm.types.inventory_tier_status.InventoryTierStatus"
    """PENDING while a requested plan is not yet in effect, usually for a few seconds after PutInventoryConfiguration. ACTIVE after the plan takes effect. A scheduled downgrade or end of the plan shows as ACTIVE with a ScheduledChange."""
    scheduled_change: NotRequired[
        "capo_acm.types.inventory_tier_scheduled_change.InventoryTierScheduledChange"
    ]
    """A change that is scheduled but not yet in effect: a move to a lower plan, or the end of the plan. Absent when no change is scheduled."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: InventoryTierConfiguration) -> dict:
    out: dict = {}
    import capo_acm.types.inventory_tier

    out["Tier"] = capo_acm.types.inventory_tier.serialize_aws_json_1_1(value["tier"])
    import capo_acm.types.inventory_tier_status

    out["Status"] = capo_acm.types.inventory_tier_status.serialize_aws_json_1_1(
        value["status"]
    )
    if "scheduled_change" in value:
        import capo_acm.types.inventory_tier_scheduled_change

        out["ScheduledChange"] = (
            capo_acm.types.inventory_tier_scheduled_change.serialize_aws_json_1_1(
                value["scheduled_change"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> InventoryTierConfiguration:
    out: InventoryTierConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Tier") is not None:
        import capo_acm.types.inventory_tier

        out["tier"] = capo_acm.types.inventory_tier.deserialize_aws_json_1_1(
            data["Tier"]
        )
    else:
        import typing

        out["tier"] = typing.cast("capo_acm.types.inventory_tier.InventoryTier", "")
    if data.get("Status") is not None:
        import capo_acm.types.inventory_tier_status

        out["status"] = capo_acm.types.inventory_tier_status.deserialize_aws_json_1_1(
            data["Status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_acm.types.inventory_tier_status.InventoryTierStatus", ""
        )
    if data.get("ScheduledChange") is not None:
        import capo_acm.types.inventory_tier_scheduled_change

        out["scheduled_change"] = (
            capo_acm.types.inventory_tier_scheduled_change.deserialize_aws_json_1_1(
                data["ScheduledChange"]
            )
        )
    return out
