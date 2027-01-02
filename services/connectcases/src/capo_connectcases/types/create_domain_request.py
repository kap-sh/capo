"""Generated from Smithy shape ``com.amazonaws.connectcases#CreateDomainRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connectcases.types.domain_name


class CreateDomainRequest(TypedDict, closed=True):
    name: "capo_connectcases.types.domain_name.DomainName"
    """<p>The name for your Cases domain. It must be unique for your Amazon Web Services account.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateDomainRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    return out
