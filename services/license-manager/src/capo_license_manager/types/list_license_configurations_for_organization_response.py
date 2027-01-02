"""Generated from Smithy shape ``com.amazonaws.licensemanager#ListLicenseConfigurationsForOrganizationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.license_configurations
    import capo_license_manager.types.string


class ListLicenseConfigurationsForOrganizationResponse(TypedDict, closed=True):
    license_configurations: NotRequired[
        "capo_license_manager.types.license_configurations.LicenseConfigurations"
    ]
    """<p>License configurations.</p>"""
    next_token: NotRequired["capo_license_manager.types.string.String"]
    """<p>Token for the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> ListLicenseConfigurationsForOrganizationResponse:
    out: ListLicenseConfigurationsForOrganizationResponse = {}  # type: ignore[typeddict-item]
    if data.get("LicenseConfigurations") is not None:
        import capo_license_manager.types.license_configurations

        out["license_configurations"] = (
            capo_license_manager.types.license_configurations._deserialize_aws_json_1_1(
                data["LicenseConfigurations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
