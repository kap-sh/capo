"""Generated from Smithy shape ``com.amazonaws.licensemanager#LicenseConfigurationAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.date_time
    import capo_license_manager.types.resource_type
    import capo_license_manager.types.string


class LicenseConfigurationAssociation(TypedDict, closed=True):
    resource_arn: NotRequired["capo_license_manager.types.string.String"]
    """<p>Amazon Resource Name (ARN) of the resource.</p>"""
    resource_type: NotRequired["capo_license_manager.types.resource_type.ResourceType"]
    """<p>Type of server resource.</p>"""
    resource_owner_id: NotRequired["capo_license_manager.types.string.String"]
    """<p>ID of the Amazon Web Services account that owns the resource consuming licenses.</p>"""
    association_time: NotRequired["capo_license_manager.types.date_time.DateTime"]
    """<p>Time when the license configuration was associated with the resource.</p>"""
    ami_association_scope: NotRequired["capo_license_manager.types.string.String"]
    """<p>Scope of AMI associations. The possible value is <code>cross-account</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LicenseConfigurationAssociation:
    out: LicenseConfigurationAssociation = {}  # type: ignore[typeddict-item]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    if data.get("ResourceType") is not None:
        import capo_license_manager.types.resource_type

        out["resource_type"] = (
            capo_license_manager.types.resource_type._deserialize_aws_json_1_1(
                data["ResourceType"]
            )
        )
    if data.get("ResourceOwnerId") is not None:
        out["resource_owner_id"] = data["ResourceOwnerId"]
    if data.get("AssociationTime") is not None:
        import capo_license_manager.types.date_time

        out["association_time"] = (
            capo_license_manager.types.date_time._deserialize_aws_json_1_1(
                data["AssociationTime"]
            )
        )
    if data.get("AmiAssociationScope") is not None:
        out["ami_association_scope"] = data["AmiAssociationScope"]
    return out
