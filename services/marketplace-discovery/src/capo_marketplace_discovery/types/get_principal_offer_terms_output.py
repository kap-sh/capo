"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#GetPrincipalOfferTermsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.locale
    import capo_marketplace_discovery.types.next_token
    import capo_marketplace_discovery.types.principal_offer_terms_list


class GetPrincipalOfferTermsOutput(TypedDict, closed=True):
    locale: NotRequired["capo_marketplace_discovery.types.locale.Locale"]
    terms: "capo_marketplace_discovery.types.principal_offer_terms_list.PrincipalOfferTermsList"
    """<p>The terms attached to the principal offer. Each element contains exactly one term type.</p>"""
    next_token: NotRequired["capo_marketplace_discovery.types.next_token.NextToken"]
    """<p>If the service returns <code>nextToken</code>, more results are available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again with the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. An expired pagination token returns a <code>ValidationException</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetPrincipalOfferTermsOutput) -> dict:
    out: dict = {}
    if "locale" in value:
        out["locale"] = value["locale"]
    import capo_marketplace_discovery.types.principal_offer_terms_list

    out["terms"] = (
        capo_marketplace_discovery.types.principal_offer_terms_list.serialize_json(
            value["terms"]
        )
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> GetPrincipalOfferTermsOutput:
    out: GetPrincipalOfferTermsOutput = {}  # type: ignore[typeddict-item]
    if data.get("locale") is not None:
        out["locale"] = data["locale"]
    if data.get("terms") is not None:
        import capo_marketplace_discovery.types.principal_offer_terms_list

        out["terms"] = (
            capo_marketplace_discovery.types.principal_offer_terms_list.deserialize_json(
                data["terms"]
            )
        )
    else:
        out["terms"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
