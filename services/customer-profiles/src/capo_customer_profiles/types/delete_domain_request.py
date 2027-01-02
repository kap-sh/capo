"""Generated from Smithy shape ``com.amazonaws.customerprofiles#DeleteDomainRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.name


class DeleteDomainRequest(TypedDict, closed=True):
    domain_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the domain.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteDomainRequest) -> dict:
    out: dict = {}
    return out
