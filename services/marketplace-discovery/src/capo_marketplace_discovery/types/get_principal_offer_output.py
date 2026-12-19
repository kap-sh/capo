"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#GetPrincipalOfferOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_marketplace_discovery.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_marketplace_discovery.types.agreement_resource_id
    import capo_marketplace_discovery.types.catalog
    import capo_marketplace_discovery.types.locale
    import capo_marketplace_discovery.types.nullable_string
    import capo_marketplace_discovery.types.principal_offer_id
    import capo_marketplace_discovery.types.purchase_option_badge_list
    import capo_marketplace_discovery.types.seller_information


class GetPrincipalOfferOutput(TypedDict, closed=True):
    locale: NotRequired["capo_marketplace_discovery.types.locale.Locale"]
    principal_offer_id: (
        "capo_marketplace_discovery.types.principal_offer_id.PrincipalOfferId"
    )
    """<p>The unique identifier of the principal offer.</p>"""
    catalog: "capo_marketplace_discovery.types.catalog.Catalog"
    """<p>The name of the catalog that the principal offer belongs to.</p>"""
    principal_offer_name: NotRequired[
        "capo_marketplace_discovery.types.nullable_string.NullableString"
    ]
    """<p>The display name of the principal offer. The seller provides this free-form text.</p>"""
    available_from_time: NotRequired["datetime.datetime"]
    """<p>The date and time when the principal offer became available to you.</p>"""
    expiration_time: NotRequired["datetime.datetime"]
    """<p>The date and time until which you can accept the principal offer. This value is null for principal offers that never expire.</p>"""
    seller_of_record: (
        "capo_marketplace_discovery.types.seller_information.SellerInformation"
    )
    """<p>The entity responsible for selling this principal offer.</p>"""
    agreement_proposal_id: (
        "capo_marketplace_discovery.types.agreement_resource_id.AgreementResourceId"
    )
    """<p>An encoded string that you pass when you accept the terms and create an agreement.</p>"""
    badges: "capo_marketplace_discovery.types.purchase_option_badge_list.PurchaseOptionBadgeList"
    """<p>Badges indicating special attributes of the principal offer, such as private pricing.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetPrincipalOfferOutput) -> dict:
    out: dict = {}
    if "locale" in value:
        out["locale"] = value["locale"]
    out["principalOfferId"] = value["principal_offer_id"]
    out["catalog"] = value["catalog"]
    if "principal_offer_name" in value:
        out["principalOfferName"] = value["principal_offer_name"]
    if "available_from_time" in value:
        import capo_marketplace_discovery.types._prelude.timestamp

        out["availableFromTime"] = (
            capo_marketplace_discovery.types._prelude.timestamp.serialize_json(
                value["available_from_time"]
            )
        )
    if "expiration_time" in value:
        import capo_marketplace_discovery.types._prelude.timestamp

        out["expirationTime"] = (
            capo_marketplace_discovery.types._prelude.timestamp.serialize_json(
                value["expiration_time"]
            )
        )
    import capo_marketplace_discovery.types.seller_information

    out["sellerOfRecord"] = (
        capo_marketplace_discovery.types.seller_information.serialize_json(
            value["seller_of_record"]
        )
    )
    out["agreementProposalId"] = value["agreement_proposal_id"]
    import capo_marketplace_discovery.types.purchase_option_badge_list

    out["badges"] = (
        capo_marketplace_discovery.types.purchase_option_badge_list.serialize_json(
            value["badges"]
        )
    )
    return out


def deserialize_json(data: dict) -> GetPrincipalOfferOutput:
    out: GetPrincipalOfferOutput = {}  # type: ignore[typeddict-item]
    if data.get("locale") is not None:
        out["locale"] = data["locale"]
    if data.get("principalOfferId") is not None:
        out["principal_offer_id"] = data["principalOfferId"]
    else:
        out["principal_offer_id"] = ""
    if data.get("catalog") is not None:
        out["catalog"] = data["catalog"]
    else:
        out["catalog"] = ""
    if data.get("principalOfferName") is not None:
        out["principal_offer_name"] = data["principalOfferName"]
    if data.get("availableFromTime") is not None:
        import capo_marketplace_discovery.types._prelude.timestamp

        out["available_from_time"] = (
            capo_marketplace_discovery.types._prelude.timestamp.deserialize_json(
                data["availableFromTime"]
            )
        )
    if data.get("expirationTime") is not None:
        import capo_marketplace_discovery.types._prelude.timestamp

        out["expiration_time"] = (
            capo_marketplace_discovery.types._prelude.timestamp.deserialize_json(
                data["expirationTime"]
            )
        )
    if data.get("sellerOfRecord") is not None:
        import capo_marketplace_discovery.types.seller_information

        out["seller_of_record"] = (
            capo_marketplace_discovery.types.seller_information.deserialize_json(
                data["sellerOfRecord"]
            )
        )
    else:
        raise DeserializationError("GetPrincipalOfferOutput.seller_of_record required")
    if data.get("agreementProposalId") is not None:
        out["agreement_proposal_id"] = data["agreementProposalId"]
    else:
        out["agreement_proposal_id"] = ""
    if data.get("badges") is not None:
        import capo_marketplace_discovery.types.purchase_option_badge_list

        out["badges"] = (
            capo_marketplace_discovery.types.purchase_option_badge_list.deserialize_json(
                data["badges"]
            )
        )
    else:
        out["badges"] = []
    return out
