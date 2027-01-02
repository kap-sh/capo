"""Generated from Smithy shape ``com.amazonaws.licensemanager#ListLicenseSpecificationsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.license_specifications
    import capo_license_manager.types.string


class ListLicenseSpecificationsForResourceResponse(TypedDict, closed=True):
    license_specifications: NotRequired[
        "capo_license_manager.types.license_specifications.LicenseSpecifications"
    ]
    """<p>License configurations associated with a resource.</p>"""
    next_token: NotRequired["capo_license_manager.types.string.String"]
    """<p>Token for the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> ListLicenseSpecificationsForResourceResponse:
    out: ListLicenseSpecificationsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("LicenseSpecifications") is not None:
        import capo_license_manager.types.license_specifications

        out["license_specifications"] = (
            capo_license_manager.types.license_specifications._deserialize_aws_json_1_1(
                data["LicenseSpecifications"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
