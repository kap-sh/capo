"""Generated from Smithy shape ``com.amazonaws.appsync#AssociateApiRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.domain_name
    import capo_appsync.types.string


class AssociateApiRequest(TypedDict, closed=True):
    domain_name: "capo_appsync.types.domain_name.DomainName"
    """<p>The domain name.</p>"""
    api_id: "capo_appsync.types.string.String"
    """<p>The API ID. Private APIs can not be associated with custom domains.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AssociateApiRequest) -> dict:
    out: dict = {}
    out["apiId"] = value["api_id"]
    return out
