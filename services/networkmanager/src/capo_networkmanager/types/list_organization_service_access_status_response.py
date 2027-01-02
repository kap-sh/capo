"""Generated from Smithy shape ``com.amazonaws.networkmanager#ListOrganizationServiceAccessStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.next_token
    import capo_networkmanager.types.organization_status


class ListOrganizationServiceAccessStatusResponse(TypedDict, closed=True):
    organization_status: NotRequired[
        "capo_networkmanager.types.organization_status.OrganizationStatus"
    ]
    """<p>Displays the status of an Amazon Web Services Organization.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListOrganizationServiceAccessStatusResponse:
    out: ListOrganizationServiceAccessStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("OrganizationStatus") is not None:
        import capo_networkmanager.types.organization_status

        out["organization_status"] = (
            capo_networkmanager.types.organization_status._deserialize_json(
                data["OrganizationStatus"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
