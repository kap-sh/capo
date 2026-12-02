"""Generated from Smithy shape ``com.amazonaws.acm#PutInventoryConfigurationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_acm.errors import DeserializationError

if TYPE_CHECKING:
    import capo_acm.types.account_scope
    import capo_acm.types.inventory_expiry_notification
    import capo_acm.types.inventory_status
    import capo_acm.types.inventory_tier
    import capo_acm.types.lifecycle_management
    import capo_acm.types.regional_scope


class PutInventoryConfigurationInput(TypedDict, closed=True):
    regional_scope: "capo_acm.types.regional_scope.RegionalScope"
    """The Regions to collect from."""
    account_scope: "capo_acm.types.account_scope.AccountScope"
    """The accounts to collect from."""
    data_retention_days: NotRequired["int"]
    """How many days inventory data is kept, 90 to 365. When omitted, retention is set to 90 days, even if a different value is stored."""
    status: "capo_acm.types.inventory_status.InventoryStatus"
    """ENABLED turns collection on. DISABLED turns collection off and keeps an existing configuration. If the organization has an ACM plan, DISABLED instead ends the plan at the end of the billing period. Collection stays on until then, and the configuration's Status stays ENABLED. To see when the plan ends, read InventoryTierConfiguration.ScheduledChange with GetInventoryConfiguration. Certificate actions for organizations still turn off immediately. Without a plan, DISABLED turns collection off immediately. DISABLED cannot create the organization's first configuration."""
    lifecycle_management: NotRequired[
        "capo_acm.types.lifecycle_management.LifecycleManagement"
    ]
    """Turns Certificate actions for organizations on or off. Certificate actions are the operations that act on certificates and certificate authorities in the organization's member accounts, such as RenewMemberCertificate. Omit it to keep the stored value."""
    expiry_notification: NotRequired[
        "capo_acm.types.inventory_expiry_notification.InventoryExpiryNotification"
    ]
    """Certificate expiry notifications. Omit it to keep the stored setting. Set Enabled to false to turn notifications off. Members you leave out of ExpiryNotification take their defaults."""
    inventory_tier: NotRequired["capo_acm.types.inventory_tier.InventoryTier"]
    """The organization's ACM plan: Essentials or Pro. This API calls the ACM plan the inventory tier. Omit it to keep the current plan. With Status ENABLED, this is the plan to subscribe to. While the organization has no plan, such as on the first call, a call with Status ENABLED must name one. Otherwise, it returns ValidationException. With Status DISABLED, it is ignored, and the plan ends at the end of the billing period. Only the organization's management account can start, change, or end the plan. A delegated administrator call that would do so returns AccessDeniedException, even when its IAM policy allows the action. PutInventoryConfiguration never returns the plan. A template or script that always sends the same plan undoes a plan set another way. For example, it changes an upgrade made in the console back to the plan it sends. To leave the plan as it is, omit InventoryTier."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: PutInventoryConfigurationInput) -> dict:
    out: dict = {}
    import capo_acm.types.regional_scope

    out["RegionalScope"] = capo_acm.types.regional_scope.serialize_aws_json_1_1(
        value["regional_scope"]
    )
    import capo_acm.types.account_scope

    out["AccountScope"] = capo_acm.types.account_scope.serialize_aws_json_1_1(
        value["account_scope"]
    )
    if "data_retention_days" in value:
        out["DataRetentionDays"] = value["data_retention_days"]
    import capo_acm.types.inventory_status

    out["Status"] = capo_acm.types.inventory_status.serialize_aws_json_1_1(
        value["status"]
    )
    if "lifecycle_management" in value:
        import capo_acm.types.lifecycle_management

        out["LifecycleManagement"] = (
            capo_acm.types.lifecycle_management.serialize_aws_json_1_1(
                value["lifecycle_management"]
            )
        )
    if "expiry_notification" in value:
        import capo_acm.types.inventory_expiry_notification

        out["ExpiryNotification"] = (
            capo_acm.types.inventory_expiry_notification.serialize_aws_json_1_1(
                value["expiry_notification"]
            )
        )
    if "inventory_tier" in value:
        import capo_acm.types.inventory_tier

        out["InventoryTier"] = capo_acm.types.inventory_tier.serialize_aws_json_1_1(
            value["inventory_tier"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> PutInventoryConfigurationInput:
    out: PutInventoryConfigurationInput = {}  # type: ignore[typeddict-item]
    if data.get("RegionalScope") is not None:
        import capo_acm.types.regional_scope

        out["regional_scope"] = capo_acm.types.regional_scope.deserialize_aws_json_1_1(
            data["RegionalScope"]
        )
    else:
        raise DeserializationError(
            "PutInventoryConfigurationInput.regional_scope required"
        )
    if data.get("AccountScope") is not None:
        import capo_acm.types.account_scope

        out["account_scope"] = capo_acm.types.account_scope.deserialize_aws_json_1_1(
            data["AccountScope"]
        )
    else:
        raise DeserializationError(
            "PutInventoryConfigurationInput.account_scope required"
        )
    if data.get("DataRetentionDays") is not None:
        out["data_retention_days"] = data["DataRetentionDays"]
    if data.get("Status") is not None:
        import capo_acm.types.inventory_status

        out["status"] = capo_acm.types.inventory_status.deserialize_aws_json_1_1(
            data["Status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_acm.types.inventory_status.InventoryStatus", ""
        )
    if data.get("LifecycleManagement") is not None:
        import capo_acm.types.lifecycle_management

        out["lifecycle_management"] = (
            capo_acm.types.lifecycle_management.deserialize_aws_json_1_1(
                data["LifecycleManagement"]
            )
        )
    if data.get("ExpiryNotification") is not None:
        import capo_acm.types.inventory_expiry_notification

        out["expiry_notification"] = (
            capo_acm.types.inventory_expiry_notification.deserialize_aws_json_1_1(
                data["ExpiryNotification"]
            )
        )
    if data.get("InventoryTier") is not None:
        import capo_acm.types.inventory_tier

        out["inventory_tier"] = capo_acm.types.inventory_tier.deserialize_aws_json_1_1(
            data["InventoryTier"]
        )
    return out
