"""Generated from Smithy shape ``com.amazonaws.networkmanager#StartOrganizationServiceAccessUpdateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.organization_status


class StartOrganizationServiceAccessUpdateResponse(TypedDict, closed=True):
    organization_status: NotRequired[
        "capo_networkmanager.types.organization_status.OrganizationStatus"
    ]
    """<p>The status of the service access update request for an Amazon Web Services Organization.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartOrganizationServiceAccessUpdateResponse:
    out: StartOrganizationServiceAccessUpdateResponse = {}  # type: ignore[typeddict-item]
    if data.get("OrganizationStatus") is not None:
        import capo_networkmanager.types.organization_status

        out["organization_status"] = (
            capo_networkmanager.types.organization_status._deserialize_json(
                data["OrganizationStatus"]
            )
        )
    return out
