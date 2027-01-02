"""Generated from Smithy shape ``com.amazonaws.licensemanager#ListReceivedLicensesForOrganizationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.granted_license_list
    import capo_license_manager.types.string


class ListReceivedLicensesForOrganizationResponse(TypedDict, closed=True):
    licenses: NotRequired[
        "capo_license_manager.types.granted_license_list.GrantedLicenseList"
    ]
    """<p>Lists the licenses the organization has received.</p>"""
    next_token: NotRequired["capo_license_manager.types.string.String"]
    """<p>Token for the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> ListReceivedLicensesForOrganizationResponse:
    out: ListReceivedLicensesForOrganizationResponse = {}  # type: ignore[typeddict-item]
    if data.get("Licenses") is not None:
        import capo_license_manager.types.granted_license_list

        out["licenses"] = (
            capo_license_manager.types.granted_license_list._deserialize_aws_json_1_1(
                data["Licenses"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
