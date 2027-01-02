"""Generated from Smithy shape ``com.amazonaws.licensemanager#ListUsageForLicenseConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.license_configuration_usage_list
    import capo_license_manager.types.string


class ListUsageForLicenseConfigurationResponse(TypedDict, closed=True):
    license_configuration_usage_list: NotRequired[
        "capo_license_manager.types.license_configuration_usage_list.LicenseConfigurationUsageList"
    ]
    """<p>Information about the license configurations.</p>"""
    next_token: NotRequired["capo_license_manager.types.string.String"]
    """<p>Token for the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListUsageForLicenseConfigurationResponse:
    out: ListUsageForLicenseConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("LicenseConfigurationUsageList") is not None:
        import capo_license_manager.types.license_configuration_usage_list

        out["license_configuration_usage_list"] = (
            capo_license_manager.types.license_configuration_usage_list._deserialize_aws_json_1_1(
                data["LicenseConfigurationUsageList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
