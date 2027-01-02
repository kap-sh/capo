"""Generated from Smithy shape ``com.amazonaws.licensemanager#GetLicenseConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.automated_discovery_information
    import capo_license_manager.types.box_boolean
    import capo_license_manager.types.box_long
    import capo_license_manager.types.consumed_license_summary_list
    import capo_license_manager.types.license_counting_type
    import capo_license_manager.types.managed_resource_summary_list
    import capo_license_manager.types.product_information_list
    import capo_license_manager.types.string
    import capo_license_manager.types.string_list
    import capo_license_manager.types.tag_list


class GetLicenseConfigurationResponse(TypedDict, closed=True):
    license_configuration_id: NotRequired["capo_license_manager.types.string.String"]
    """<p>Unique ID for the license configuration.</p>"""
    license_configuration_arn: NotRequired["capo_license_manager.types.string.String"]
    """<p>Amazon Resource Name (ARN) of the license configuration.</p>"""
    name: NotRequired["capo_license_manager.types.string.String"]
    """<p>Name of the license configuration.</p>"""
    description: NotRequired["capo_license_manager.types.string.String"]
    """<p>Description of the license configuration.</p>"""
    license_counting_type: NotRequired[
        "capo_license_manager.types.license_counting_type.LicenseCountingType"
    ]
    """<p>Dimension for which the licenses are counted.</p>"""
    license_rules: NotRequired["capo_license_manager.types.string_list.StringList"]
    """<p>License rules.</p>"""
    license_count: NotRequired["capo_license_manager.types.box_long.BoxLong"]
    """<p>Number of available licenses.</p>"""
    license_count_hard_limit: NotRequired[
        "capo_license_manager.types.box_boolean.BoxBoolean"
    ]
    """<p>Sets the number of available licenses as a hard limit.</p>"""
    consumed_licenses: NotRequired["capo_license_manager.types.box_long.BoxLong"]
    """<p>Number of licenses assigned to resources.</p>"""
    status: NotRequired["capo_license_manager.types.string.String"]
    """<p>License configuration status.</p>"""
    owner_account_id: NotRequired["capo_license_manager.types.string.String"]
    """<p>Account ID of the owner of the license configuration.</p>"""
    consumed_license_summary_list: NotRequired[
        "capo_license_manager.types.consumed_license_summary_list.ConsumedLicenseSummaryList"
    ]
    """<p>Summaries of the licenses consumed by resources.</p>"""
    managed_resource_summary_list: NotRequired[
        "capo_license_manager.types.managed_resource_summary_list.ManagedResourceSummaryList"
    ]
    """<p>Summaries of the managed resources.</p>"""
    tags: NotRequired["capo_license_manager.types.tag_list.TagList"]
    """<p>Tags for the license configuration.</p>"""
    product_information_list: NotRequired[
        "capo_license_manager.types.product_information_list.ProductInformationList"
    ]
    """<p>Product information.</p>"""
    automated_discovery_information: NotRequired[
        "capo_license_manager.types.automated_discovery_information.AutomatedDiscoveryInformation"
    ]
    """<p>Automated discovery information.</p>"""
    disassociate_when_not_found: NotRequired[
        "capo_license_manager.types.box_boolean.BoxBoolean"
    ]
    """<p>When true, disassociates a resource when software is uninstalled.</p>"""
    license_expiry: NotRequired["capo_license_manager.types.box_long.BoxLong"]
    """<p>License Expiry.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetLicenseConfigurationResponse:
    out: GetLicenseConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("LicenseConfigurationId") is not None:
        out["license_configuration_id"] = data["LicenseConfigurationId"]
    if data.get("LicenseConfigurationArn") is not None:
        out["license_configuration_arn"] = data["LicenseConfigurationArn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("LicenseCountingType") is not None:
        import capo_license_manager.types.license_counting_type

        out["license_counting_type"] = (
            capo_license_manager.types.license_counting_type._deserialize_aws_json_1_1(
                data["LicenseCountingType"]
            )
        )
    if data.get("LicenseRules") is not None:
        import capo_license_manager.types.string_list

        out["license_rules"] = (
            capo_license_manager.types.string_list._deserialize_aws_json_1_1(
                data["LicenseRules"]
            )
        )
    if data.get("LicenseCount") is not None:
        out["license_count"] = data["LicenseCount"]
    if data.get("LicenseCountHardLimit") is not None:
        out["license_count_hard_limit"] = data["LicenseCountHardLimit"]
    if data.get("ConsumedLicenses") is not None:
        out["consumed_licenses"] = data["ConsumedLicenses"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("OwnerAccountId") is not None:
        out["owner_account_id"] = data["OwnerAccountId"]
    if data.get("ConsumedLicenseSummaryList") is not None:
        import capo_license_manager.types.consumed_license_summary_list

        out["consumed_license_summary_list"] = (
            capo_license_manager.types.consumed_license_summary_list._deserialize_aws_json_1_1(
                data["ConsumedLicenseSummaryList"]
            )
        )
    if data.get("ManagedResourceSummaryList") is not None:
        import capo_license_manager.types.managed_resource_summary_list

        out["managed_resource_summary_list"] = (
            capo_license_manager.types.managed_resource_summary_list._deserialize_aws_json_1_1(
                data["ManagedResourceSummaryList"]
            )
        )
    if data.get("Tags") is not None:
        import capo_license_manager.types.tag_list

        out["tags"] = capo_license_manager.types.tag_list._deserialize_aws_json_1_1(
            data["Tags"]
        )
    if data.get("ProductInformationList") is not None:
        import capo_license_manager.types.product_information_list

        out["product_information_list"] = (
            capo_license_manager.types.product_information_list._deserialize_aws_json_1_1(
                data["ProductInformationList"]
            )
        )
    if data.get("AutomatedDiscoveryInformation") is not None:
        import capo_license_manager.types.automated_discovery_information

        out["automated_discovery_information"] = (
            capo_license_manager.types.automated_discovery_information._deserialize_aws_json_1_1(
                data["AutomatedDiscoveryInformation"]
            )
        )
    if data.get("DisassociateWhenNotFound") is not None:
        out["disassociate_when_not_found"] = data["DisassociateWhenNotFound"]
    if data.get("LicenseExpiry") is not None:
        out["license_expiry"] = data["LicenseExpiry"]
    return out
