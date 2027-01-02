"""Generated from Smithy shape ``com.amazonaws.licensemanager#ResourceInventory``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.resource_type
    import capo_license_manager.types.string
    import capo_license_manager.types.string_list


class ResourceInventory(TypedDict, closed=True):
    resource_id: NotRequired["capo_license_manager.types.string.String"]
    """<p>ID of the resource.</p>"""
    resource_type: NotRequired["capo_license_manager.types.resource_type.ResourceType"]
    """<p>Type of resource.</p>"""
    resource_arn: NotRequired["capo_license_manager.types.string.String"]
    """<p>Amazon Resource Name (ARN) of the resource.</p>"""
    platform: NotRequired["capo_license_manager.types.string.String"]
    """<p>Platform of the resource.</p>"""
    platform_version: NotRequired["capo_license_manager.types.string.String"]
    """<p>Platform version of the resource in the inventory.</p>"""
    resource_owning_account_id: NotRequired["capo_license_manager.types.string.String"]
    """<p>ID of the account that owns the resource.</p>"""
    marketplace_product_codes: NotRequired[
        "capo_license_manager.types.string_list.StringList"
    ]
    """<p>List of Marketplace product codes associated with the resource.</p>"""
    usage_operation: NotRequired["capo_license_manager.types.string.String"]
    """<p>Usage operation value that corresponds to the license type for billing purposes.</p>"""
    ami_id: NotRequired["capo_license_manager.types.string.String"]
    """<p>Amazon Machine Image (AMI) ID associated with the resource.</p>"""
    host_id: NotRequired["capo_license_manager.types.string.String"]
    """<p>Dedicated Host ID where the resource is running.</p>"""
    region: NotRequired["capo_license_manager.types.string.String"]
    """<p>Region where the resource is located.</p>"""
    instance_type: NotRequired["capo_license_manager.types.string.String"]
    """<p>EC2 instance type of the resource.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResourceInventory:
    out: ResourceInventory = {}  # type: ignore[typeddict-item]
    if data.get("ResourceId") is not None:
        out["resource_id"] = data["ResourceId"]
    if data.get("ResourceType") is not None:
        import capo_license_manager.types.resource_type

        out["resource_type"] = (
            capo_license_manager.types.resource_type._deserialize_aws_json_1_1(
                data["ResourceType"]
            )
        )
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    if data.get("Platform") is not None:
        out["platform"] = data["Platform"]
    if data.get("PlatformVersion") is not None:
        out["platform_version"] = data["PlatformVersion"]
    if data.get("ResourceOwningAccountId") is not None:
        out["resource_owning_account_id"] = data["ResourceOwningAccountId"]
    if data.get("MarketplaceProductCodes") is not None:
        import capo_license_manager.types.string_list

        out["marketplace_product_codes"] = (
            capo_license_manager.types.string_list._deserialize_aws_json_1_1(
                data["MarketplaceProductCodes"]
            )
        )
    if data.get("UsageOperation") is not None:
        out["usage_operation"] = data["UsageOperation"]
    if data.get("AmiId") is not None:
        out["ami_id"] = data["AmiId"]
    if data.get("HostId") is not None:
        out["host_id"] = data["HostId"]
    if data.get("Region") is not None:
        out["region"] = data["Region"]
    if data.get("InstanceType") is not None:
        out["instance_type"] = data["InstanceType"]
    return out
