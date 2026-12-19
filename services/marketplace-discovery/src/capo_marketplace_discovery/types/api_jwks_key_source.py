"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ApiJwksKeySource``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.url


class ApiJwksKeySource(TypedDict, closed=True):
    jwks_uri: "capo_marketplace_discovery.types.url.URL"
    """<p>The HTTPS URL of the seller's JSON Web Key Set.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ApiJwksKeySource) -> dict:
    out: dict = {}
    out["jwksUri"] = value["jwks_uri"]
    return out


def deserialize_json(data: dict) -> ApiJwksKeySource:
    out: ApiJwksKeySource = {}  # type: ignore[typeddict-item]
    if data.get("jwksUri") is not None:
        out["jwks_uri"] = data["jwksUri"]
    else:
        out["jwks_uri"] = ""
    return out
