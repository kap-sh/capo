"""Generated from Smithy shape ``com.amazonaws.workspacesthinclient#UpdateSoftwareSetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces_thin_client.types.software_set_id
    import capo_workspaces_thin_client.types.software_set_validation_status


class UpdateSoftwareSetRequest(TypedDict, closed=True):
    id: "capo_workspaces_thin_client.types.software_set_id.SoftwareSetId"
    """<p>The ID of the software set to update.</p>"""
    validation_status: "capo_workspaces_thin_client.types.software_set_validation_status.SoftwareSetValidationStatus"
    """<p>An option to define if the software set has been validated.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateSoftwareSetRequest) -> dict:
    out: dict = {}
    import capo_workspaces_thin_client.types.software_set_validation_status

    out["validationStatus"] = (
        capo_workspaces_thin_client.types.software_set_validation_status._serialize_json(
            value["validation_status"]
        )
    )
    return out
