"""Generated from Smithy shape ``com.amazonaws.licensemanager#LicenseConfigurationUsage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.box_long
    import capo_license_manager.types.date_time
    import capo_license_manager.types.resource_type
    import capo_license_manager.types.string


class LicenseConfigurationUsage(TypedDict, closed=True):
    resource_arn: NotRequired["capo_license_manager.types.string.String"]
    """<p>Amazon Resource Name (ARN) of the resource.</p>"""
    resource_type: NotRequired["capo_license_manager.types.resource_type.ResourceType"]
    """<p>Type of resource.</p>"""
    resource_status: NotRequired["capo_license_manager.types.string.String"]
    """<p>Status of the resource.</p>"""
    resource_owner_id: NotRequired["capo_license_manager.types.string.String"]
    """<p>ID of the account that owns the resource.</p>"""
    association_time: NotRequired["capo_license_manager.types.date_time.DateTime"]
    """<p>Time when the license configuration was initially associated with the resource.</p>"""
    consumed_licenses: NotRequired["capo_license_manager.types.box_long.BoxLong"]
    """<p>Number of licenses consumed by the resource.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LicenseConfigurationUsage:
    out: LicenseConfigurationUsage = {}  # type: ignore[typeddict-item]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    if data.get("ResourceType") is not None:
        import capo_license_manager.types.resource_type

        out["resource_type"] = (
            capo_license_manager.types.resource_type._deserialize_aws_json_1_1(
                data["ResourceType"]
            )
        )
    if data.get("ResourceStatus") is not None:
        out["resource_status"] = data["ResourceStatus"]
    if data.get("ResourceOwnerId") is not None:
        out["resource_owner_id"] = data["ResourceOwnerId"]
    if data.get("AssociationTime") is not None:
        import capo_license_manager.types.date_time

        out["association_time"] = (
            capo_license_manager.types.date_time._deserialize_aws_json_1_1(
                data["AssociationTime"]
            )
        )
    if data.get("ConsumedLicenses") is not None:
        out["consumed_licenses"] = data["ConsumedLicenses"]
    return out
