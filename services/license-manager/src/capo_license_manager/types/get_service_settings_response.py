"""Generated from Smithy shape ``com.amazonaws.licensemanager#GetServiceSettingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.box_boolean
    import capo_license_manager.types.organization_configuration
    import capo_license_manager.types.service_status
    import capo_license_manager.types.string
    import capo_license_manager.types.string_list


class GetServiceSettingsResponse(TypedDict, closed=True):
    s3_bucket_arn: NotRequired["capo_license_manager.types.string.String"]
    """<p>Regional S3 bucket path for storing reports, license trail event data, discovery data, and so on.</p>"""
    sns_topic_arn: NotRequired["capo_license_manager.types.string.String"]
    """<p>SNS topic configured to receive notifications from License Manager.</p>"""
    organization_configuration: NotRequired[
        "capo_license_manager.types.organization_configuration.OrganizationConfiguration"
    ]
    """<p>Indicates whether Organizations is integrated with License Manager for cross-account discovery.</p>"""
    enable_cross_accounts_discovery: NotRequired[
        "capo_license_manager.types.box_boolean.BoxBoolean"
    ]
    """<p>Indicates whether cross-account discovery is enabled.</p>"""
    license_manager_resource_share_arn: NotRequired[
        "capo_license_manager.types.string.String"
    ]
    """<p>Amazon Resource Name (ARN) of the resource share. The License Manager management account provides member accounts with access to this share.</p>"""
    cross_region_discovery_home_region: NotRequired[
        "capo_license_manager.types.string.String"
    ]
    """<p>Cross region discovery home region.</p>"""
    cross_region_discovery_source_regions: NotRequired[
        "capo_license_manager.types.string_list.StringList"
    ]
    """<p>Cross region discovery source regions.</p>"""
    service_status: NotRequired[
        "capo_license_manager.types.service_status.ServiceStatus"
    ]
    """<p>Service status.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetServiceSettingsResponse:
    out: GetServiceSettingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("S3BucketArn") is not None:
        out["s3_bucket_arn"] = data["S3BucketArn"]
    if data.get("SnsTopicArn") is not None:
        out["sns_topic_arn"] = data["SnsTopicArn"]
    if data.get("OrganizationConfiguration") is not None:
        import capo_license_manager.types.organization_configuration

        out["organization_configuration"] = (
            capo_license_manager.types.organization_configuration._deserialize_aws_json_1_1(
                data["OrganizationConfiguration"]
            )
        )
    if data.get("EnableCrossAccountsDiscovery") is not None:
        out["enable_cross_accounts_discovery"] = data["EnableCrossAccountsDiscovery"]
    if data.get("LicenseManagerResourceShareArn") is not None:
        out["license_manager_resource_share_arn"] = data[
            "LicenseManagerResourceShareArn"
        ]
    if data.get("CrossRegionDiscoveryHomeRegion") is not None:
        out["cross_region_discovery_home_region"] = data[
            "CrossRegionDiscoveryHomeRegion"
        ]
    if data.get("CrossRegionDiscoverySourceRegions") is not None:
        import capo_license_manager.types.string_list

        out["cross_region_discovery_source_regions"] = (
            capo_license_manager.types.string_list._deserialize_aws_json_1_1(
                data["CrossRegionDiscoverySourceRegions"]
            )
        )
    if data.get("ServiceStatus") is not None:
        import capo_license_manager.types.service_status

        out["service_status"] = (
            capo_license_manager.types.service_status._deserialize_aws_json_1_1(
                data["ServiceStatus"]
            )
        )
    return out
