"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DeleteDomainAssociationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.custom_domain_name


class DeleteDomainAssociationRequest(TypedDict, closed=True):
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    domain_name: "capo_amplifygen3.types.custom_domain_name.CustomDomainName"
    """<p>The fully qualified domain name.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteDomainAssociationRequest) -> dict:
    out: dict = {}
    return out
