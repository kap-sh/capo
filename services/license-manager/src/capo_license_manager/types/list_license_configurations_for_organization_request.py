"""Generated from Smithy shape ``com.amazonaws.licensemanager#ListLicenseConfigurationsForOrganizationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.box_integer
    import capo_license_manager.types.filters
    import capo_license_manager.types.string
    import capo_license_manager.types.string_list


class ListLicenseConfigurationsForOrganizationRequest(TypedDict, closed=True):
    license_configuration_arns: NotRequired[
        "capo_license_manager.types.string_list.StringList"
    ]
    """<p>License configuration ARNs.</p>"""
    max_results: NotRequired["capo_license_manager.types.box_integer.BoxInteger"]
    """<p>Maximum number of results to return in a single call.</p>"""
    next_token: NotRequired["capo_license_manager.types.string.String"]
    """<p>Token for the next set of results.</p>"""
    filters: NotRequired["capo_license_manager.types.filters.Filters"]
    """<p>Filters to scope the results.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: ListLicenseConfigurationsForOrganizationRequest,
) -> dict:
    out: dict = {}
    if "license_configuration_arns" in value:
        import capo_license_manager.types.string_list

        out["LicenseConfigurationArns"] = (
            capo_license_manager.types.string_list._serialize_aws_json_1_1(
                value["license_configuration_arns"]
            )
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "filters" in value:
        import capo_license_manager.types.filters

        out["Filters"] = capo_license_manager.types.filters._serialize_aws_json_1_1(
            value["filters"]
        )
    return out
