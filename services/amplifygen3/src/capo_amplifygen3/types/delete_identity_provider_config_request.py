"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DeleteIdentityProviderConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_name


class DeleteIdentityProviderConfigRequest(TypedDict, closed=True):
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteIdentityProviderConfigRequest) -> dict:
    out: dict = {}
    return out
