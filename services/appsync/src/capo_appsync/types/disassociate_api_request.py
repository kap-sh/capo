"""Generated from Smithy shape ``com.amazonaws.appsync#DisassociateApiRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.domain_name


class DisassociateApiRequest(TypedDict, closed=True):
    domain_name: "capo_appsync.types.domain_name.DomainName"
    """<p>The domain name.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DisassociateApiRequest) -> dict:
    out: dict = {}
    return out
