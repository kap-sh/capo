"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#DeleteCredentialLockerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.credential_locker_id


class DeleteCredentialLockerRequest(TypedDict, closed=True):
    identifier: (
        "capo_iot_managed_integrations.types.credential_locker_id.CredentialLockerId"
    )
    """<p>The identifier of the credential locker.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteCredentialLockerRequest) -> dict:
    out: dict = {}
    return out
