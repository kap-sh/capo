"""Generated from Smithy shape ``com.amazonaws.licensemanager#ListReceivedGrantsForOrganizationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.grant_list
    import capo_license_manager.types.string


class ListReceivedGrantsForOrganizationResponse(TypedDict, closed=True):
    grants: NotRequired["capo_license_manager.types.grant_list.GrantList"]
    """<p>Lists the grants the organization has received.</p>"""
    next_token: NotRequired["capo_license_manager.types.string.String"]
    """<p>Token for the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListReceivedGrantsForOrganizationResponse:
    out: ListReceivedGrantsForOrganizationResponse = {}  # type: ignore[typeddict-item]
    if data.get("Grants") is not None:
        import capo_license_manager.types.grant_list

        out["grants"] = capo_license_manager.types.grant_list._deserialize_aws_json_1_1(
            data["Grants"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
