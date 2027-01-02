"""Generated from Smithy shape ``com.amazonaws.greengrass#CreateGroupCertificateAuthorityRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class CreateGroupCertificateAuthorityRequest(TypedDict, closed=True):
    amzn_client_token: NotRequired["capo_greengrass.types.__string.__string"]
    """A client token used to correlate requests and responses."""
    group_id: "capo_greengrass.types.__string.__string"
    """The ID of the Greengrass group."""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateGroupCertificateAuthorityRequest) -> dict:
    out: dict = {}
    return out
