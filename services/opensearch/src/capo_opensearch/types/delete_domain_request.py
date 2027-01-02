"""Generated from Smithy shape ``com.amazonaws.opensearch#DeleteDomainRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.domain_name


class DeleteDomainRequest(TypedDict, closed=True):
    domain_name: "capo_opensearch.types.domain_name.DomainName"
    """<p>The name of the domain you want to permanently delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteDomainRequest) -> dict:
    out: dict = {}
    return out
