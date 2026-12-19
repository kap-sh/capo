"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#GetPrincipalOfferInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.locale
    import capo_marketplace_discovery.types.principal_offer_id


class GetPrincipalOfferInput(TypedDict, closed=True):
    locale: NotRequired["capo_marketplace_discovery.types.locale.Locale"]
    principal_offer_id: (
        "capo_marketplace_discovery.types.principal_offer_id.PrincipalOfferId"
    )
    """<p>The unique identifier of the principal offer to retrieve.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetPrincipalOfferInput) -> dict:
    out: dict = {}
    if "locale" in value:
        out["locale"] = value["locale"]
    out["principalOfferId"] = value["principal_offer_id"]
    return out


def deserialize_json(data: dict) -> GetPrincipalOfferInput:
    out: GetPrincipalOfferInput = {}  # type: ignore[typeddict-item]
    if data.get("locale") is not None:
        out["locale"] = data["locale"]
    if data.get("principalOfferId") is not None:
        out["principal_offer_id"] = data["principalOfferId"]
    else:
        out["principal_offer_id"] = ""
    return out
