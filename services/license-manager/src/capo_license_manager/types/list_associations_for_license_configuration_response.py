"""Generated from Smithy shape ``com.amazonaws.licensemanager#ListAssociationsForLicenseConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.license_configuration_associations
    import capo_license_manager.types.string


class ListAssociationsForLicenseConfigurationResponse(TypedDict, closed=True):
    license_configuration_associations: NotRequired[
        "capo_license_manager.types.license_configuration_associations.LicenseConfigurationAssociations"
    ]
    """<p>Information about the associations for the license configuration.</p>"""
    next_token: NotRequired["capo_license_manager.types.string.String"]
    """<p>Token for the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> ListAssociationsForLicenseConfigurationResponse:
    out: ListAssociationsForLicenseConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("LicenseConfigurationAssociations") is not None:
        import capo_license_manager.types.license_configuration_associations

        out["license_configuration_associations"] = (
            capo_license_manager.types.license_configuration_associations._deserialize_aws_json_1_1(
                data["LicenseConfigurationAssociations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
