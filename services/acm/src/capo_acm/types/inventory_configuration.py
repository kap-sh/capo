"""Generated from Smithy shape ``com.amazonaws.acm#InventoryConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_acm.errors import DeserializationError

if TYPE_CHECKING:
    import capo_acm.types.account_scope
    import capo_acm.types.inventory_expiry_notification
    import capo_acm.types.inventory_notification_delivery_status
    import capo_acm.types.inventory_status
    import capo_acm.types.inventory_tier_configuration
    import capo_acm.types.lifecycle_management_configuration
    import capo_acm.types.provisioning_status
    import capo_acm.types.provisioning_status_reason
    import capo_acm.types.region
    import capo_acm.types.regional_scope


class InventoryConfiguration(TypedDict, closed=True):
    regional_scope: "capo_acm.types.regional_scope.RegionalScope"
    """The Regions collected from."""
    account_scope: "capo_acm.types.account_scope.AccountScope"
    """The accounts collected from."""
    data_retention_days: "int"
    """How many days inventory data is kept."""
    status: "capo_acm.types.inventory_status.InventoryStatus"
    """Whether collection is on. After a DISABLED request while the organization has an ACM plan, Status stays ENABLED until the plan ends at the end of the billing period."""
    provisioning_status: "capo_acm.types.provisioning_status.ProvisioningStatus"
    """How far setup of the current configuration has progressed in the organization's accounts."""
    provisioning_status_reason: NotRequired[
        "capo_acm.types.provisioning_status_reason.ProvisioningStatusReason"
    ]
    """Why setup failed. Present only when ProvisioningStatus is FAILED."""
    home_region: "capo_acm.types.region.Region"
    """The home Region: the Region where the configuration is managed. It is the Region of the first PutInventoryConfiguration call."""
    lifecycle_management: "capo_acm.types.lifecycle_management_configuration.LifecycleManagementConfiguration"
    """The state of Certificate actions for organizations. Certificate actions are the operations that act on certificates and certificate authorities in the organization's member accounts, such as RenewMemberCertificate. Status is DISABLED until certificate actions are first turned on."""
    expiry_notification: (
        "capo_acm.types.inventory_expiry_notification.InventoryExpiryNotification"
    )
    """Certificate expiry notifications as stored. Until they are configured, Enabled is false, LeadTimeDays is 7, and Frequency is ONCE."""
    last_delivery_status: NotRequired[
        "capo_acm.types.inventory_notification_delivery_status.InventoryNotificationDeliveryStatus"
    ]
    """The latest verification or delivery outcome for ExpiryNotification. Absent while inventory Status is DISABLED or notifications are off."""
    inventory_tier_configuration: NotRequired[
        "capo_acm.types.inventory_tier_configuration.InventoryTierConfiguration"
    ]
    """The organization's ACM plan. Present while the organization has a plan or one is being applied, and while a scheduled change is pending. Absent when the organization has no plan. Only GetInventoryConfiguration returns it. PutInventoryConfiguration never does."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: InventoryConfiguration) -> dict:
    out: dict = {}
    import capo_acm.types.regional_scope

    out["RegionalScope"] = capo_acm.types.regional_scope.serialize_aws_json_1_1(
        value["regional_scope"]
    )
    import capo_acm.types.account_scope

    out["AccountScope"] = capo_acm.types.account_scope.serialize_aws_json_1_1(
        value["account_scope"]
    )
    out["DataRetentionDays"] = value["data_retention_days"]
    import capo_acm.types.inventory_status

    out["Status"] = capo_acm.types.inventory_status.serialize_aws_json_1_1(
        value["status"]
    )
    import capo_acm.types.provisioning_status

    out["ProvisioningStatus"] = (
        capo_acm.types.provisioning_status.serialize_aws_json_1_1(
            value["provisioning_status"]
        )
    )
    if "provisioning_status_reason" in value:
        import capo_acm.types.provisioning_status_reason

        out["ProvisioningStatusReason"] = (
            capo_acm.types.provisioning_status_reason.serialize_aws_json_1_1(
                value["provisioning_status_reason"]
            )
        )
    out["HomeRegion"] = value["home_region"]
    import capo_acm.types.lifecycle_management_configuration

    out["LifecycleManagement"] = (
        capo_acm.types.lifecycle_management_configuration.serialize_aws_json_1_1(
            value["lifecycle_management"]
        )
    )
    import capo_acm.types.inventory_expiry_notification

    out["ExpiryNotification"] = (
        capo_acm.types.inventory_expiry_notification.serialize_aws_json_1_1(
            value["expiry_notification"]
        )
    )
    if "last_delivery_status" in value:
        import capo_acm.types.inventory_notification_delivery_status

        out["LastDeliveryStatus"] = (
            capo_acm.types.inventory_notification_delivery_status.serialize_aws_json_1_1(
                value["last_delivery_status"]
            )
        )
    if "inventory_tier_configuration" in value:
        import capo_acm.types.inventory_tier_configuration

        out["InventoryTierConfiguration"] = (
            capo_acm.types.inventory_tier_configuration.serialize_aws_json_1_1(
                value["inventory_tier_configuration"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> InventoryConfiguration:
    out: InventoryConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("RegionalScope") is not None:
        import capo_acm.types.regional_scope

        out["regional_scope"] = capo_acm.types.regional_scope.deserialize_aws_json_1_1(
            data["RegionalScope"]
        )
    else:
        raise DeserializationError("InventoryConfiguration.regional_scope required")
    if data.get("AccountScope") is not None:
        import capo_acm.types.account_scope

        out["account_scope"] = capo_acm.types.account_scope.deserialize_aws_json_1_1(
            data["AccountScope"]
        )
    else:
        raise DeserializationError("InventoryConfiguration.account_scope required")
    if data.get("DataRetentionDays") is not None:
        out["data_retention_days"] = data["DataRetentionDays"]
    else:
        out["data_retention_days"] = 0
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
    if data.get("ProvisioningStatus") is not None:
        import capo_acm.types.provisioning_status

        out["provisioning_status"] = (
            capo_acm.types.provisioning_status.deserialize_aws_json_1_1(
                data["ProvisioningStatus"]
            )
        )
    else:
        import typing

        out["provisioning_status"] = typing.cast(
            "capo_acm.types.provisioning_status.ProvisioningStatus", ""
        )
    if data.get("ProvisioningStatusReason") is not None:
        import capo_acm.types.provisioning_status_reason

        out["provisioning_status_reason"] = (
            capo_acm.types.provisioning_status_reason.deserialize_aws_json_1_1(
                data["ProvisioningStatusReason"]
            )
        )
    if data.get("HomeRegion") is not None:
        out["home_region"] = data["HomeRegion"]
    else:
        out["home_region"] = ""
    if data.get("LifecycleManagement") is not None:
        import capo_acm.types.lifecycle_management_configuration

        out["lifecycle_management"] = (
            capo_acm.types.lifecycle_management_configuration.deserialize_aws_json_1_1(
                data["LifecycleManagement"]
            )
        )
    else:
        raise DeserializationError(
            "InventoryConfiguration.lifecycle_management required"
        )
    if data.get("ExpiryNotification") is not None:
        import capo_acm.types.inventory_expiry_notification

        out["expiry_notification"] = (
            capo_acm.types.inventory_expiry_notification.deserialize_aws_json_1_1(
                data["ExpiryNotification"]
            )
        )
    else:
        raise DeserializationError(
            "InventoryConfiguration.expiry_notification required"
        )
    if data.get("LastDeliveryStatus") is not None:
        import capo_acm.types.inventory_notification_delivery_status

        out["last_delivery_status"] = (
            capo_acm.types.inventory_notification_delivery_status.deserialize_aws_json_1_1(
                data["LastDeliveryStatus"]
            )
        )
    if data.get("InventoryTierConfiguration") is not None:
        import capo_acm.types.inventory_tier_configuration

        out["inventory_tier_configuration"] = (
            capo_acm.types.inventory_tier_configuration.deserialize_aws_json_1_1(
                data["InventoryTierConfiguration"]
            )
        )
    return out
