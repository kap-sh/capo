"""Generated from Smithy shape ``com.amazonaws.connectcases#GetDomainRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connectcases.types.domain_id


class GetDomainRequest(TypedDict, closed=True):
    domain_id: "capo_connectcases.types.domain_id.DomainId"
    """<p>The unique identifier of the Cases domain. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetDomainRequest) -> dict:
    out: dict = {}
    return out
