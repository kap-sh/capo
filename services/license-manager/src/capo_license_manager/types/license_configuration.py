"""Generated from Smithy shape ``com.amazonaws.licensemanager#LicenseConfiguration``."""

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


class LicenseConfiguration(TypedDict, closed=True):
    license_configuration_id: NotRequired["capo_license_manager.types.string.String"]
    """<p>Unique ID of the license configuration.</p>"""
    license_configuration_arn: NotRequired["capo_license_manager.types.string.String"]
    """<p>Amazon Resource Name (ARN) of the license configuration.</p>"""
    name: NotRequired["capo_license_manager.types.string.String"]
    """<p>Name of the license configuration.</p>"""
    description: NotRequired["capo_license_manager.types.string.String"]
    """<p>Description of the license configuration.</p>"""
    license_counting_type: NotRequired[
        "capo_license_manager.types.license_counting_type.LicenseCountingType"
    ]
    """<p>Dimension to use to track the license inventory.</p>"""
    license_rules: NotRequired["capo_license_manager.types.string_list.StringList"]
    """<p>License rules.</p>"""
    license_count: NotRequired["capo_license_manager.types.box_long.BoxLong"]
    """<p>Number of licenses managed by the license configuration.</p>"""
    license_count_hard_limit: NotRequired[
        "capo_license_manager.types.box_boolean.BoxBoolean"
    ]
    """<p>Number of available licenses as a hard limit.</p>"""
    disassociate_when_not_found: NotRequired[
        "capo_license_manager.types.box_boolean.BoxBoolean"
    ]
    """<p>When true, disassociates a resource when software is uninstalled.</p>"""
    consumed_licenses: NotRequired["capo_license_manager.types.box_long.BoxLong"]
    """<p>Number of licenses consumed. </p>"""
    status: NotRequired["capo_license_manager.types.string.String"]
    """<p>Status of the license configuration.</p>"""
    owner_account_id: NotRequired["capo_license_manager.types.string.String"]
    """<p>Account ID of the license configuration's owner.</p>"""
    consumed_license_summary_list: NotRequired[
        "capo_license_manager.types.consumed_license_summary_list.ConsumedLicenseSummaryList"
    ]
    """<p>Summaries for licenses consumed by various resources.</p>"""
    managed_resource_summary_list: NotRequired[
        "capo_license_manager.types.managed_resource_summary_list.ManagedResourceSummaryList"
    ]
    """<p>Summaries for managed resources.</p>"""
    product_information_list: NotRequired[
        "capo_license_manager.types.product_information_list.ProductInformationList"
    ]
    """<p>Product information.</p>"""
    automated_discovery_information: NotRequired[
        "capo_license_manager.types.automated_discovery_information.AutomatedDiscoveryInformation"
    ]
    """<p>Automated discovery information.</p>"""
    license_expiry: NotRequired["capo_license_manager.types.box_long.BoxLong"]
    """<p>License configuration expiry time in Unix timestamp format.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LicenseConfiguration:
    out: LicenseConfiguration = {}  # type: ignore[typeddict-item]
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
    if data.get("DisassociateWhenNotFound") is not None:
        out["disassociate_when_not_found"] = data["DisassociateWhenNotFound"]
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
    if data.get("LicenseExpiry") is not None:
        out["license_expiry"] = data["LicenseExpiry"]
    return out
