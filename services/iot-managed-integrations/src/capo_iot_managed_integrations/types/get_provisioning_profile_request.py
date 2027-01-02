"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#GetProvisioningProfileRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.provisioning_profile_id


class GetProvisioningProfileRequest(TypedDict, closed=True):
    identifier: "capo_iot_managed_integrations.types.provisioning_profile_id.ProvisioningProfileId"
    """<p>The id of a provisioning profile.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetProvisioningProfileRequest) -> dict:
    out: dict = {}
    return out
