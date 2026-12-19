"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#PrincipalOfferSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.date_time_iso8601
    import capo_marketplace_catalog.types.principal_offer_acceptance_strategy_string
    import capo_marketplace_catalog.types.principal_offer_buyer_accounts_list
    import capo_marketplace_catalog.types.principal_offer_name_string
    import capo_marketplace_catalog.types.principal_offer_state_string
    import capo_marketplace_catalog.types.principal_offer_target_agreement_id_string
    import capo_marketplace_catalog.types.principal_offer_target_agreement_intent_string


class PrincipalOfferSummary(TypedDict, closed=True):
    name: NotRequired[
        "capo_marketplace_catalog.types.principal_offer_name_string.PrincipalOfferNameString"
    ]
    """<p>The name of the principal offer.</p>"""
    release_date: NotRequired[
        "capo_marketplace_catalog.types.date_time_iso8601.DateTimeISO8601"
    ]
    """<p>The release date of the principal offer.</p>"""
    availability_end_date: NotRequired[
        "capo_marketplace_catalog.types.date_time_iso8601.DateTimeISO8601"
    ]
    """<p>The availability end date of the principal offer.</p>"""
    buyer_accounts: NotRequired[
        "capo_marketplace_catalog.types.principal_offer_buyer_accounts_list.PrincipalOfferBuyerAccountsList"
    ]
    """<p>The buyer accounts in the principal offer.</p>"""
    state: NotRequired[
        "capo_marketplace_catalog.types.principal_offer_state_string.PrincipalOfferStateString"
    ]
    """<p>The status of the principal offer.</p>"""
    target_agreement_id: NotRequired[
        "capo_marketplace_catalog.types.principal_offer_target_agreement_id_string.PrincipalOfferTargetAgreementIdString"
    ]
    """<p>The target agreement ID of the principal offer.</p>"""
    target_agreement_intent: NotRequired[
        "capo_marketplace_catalog.types.principal_offer_target_agreement_intent_string.PrincipalOfferTargetAgreementIntentString"
    ]
    """<p>The target agreement intent of the principal offer.</p>"""
    acceptance_strategy: NotRequired[
        "capo_marketplace_catalog.types.principal_offer_acceptance_strategy_string.PrincipalOfferAcceptanceStrategyString"
    ]
    """<p>The acceptance strategy of the principal offer.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PrincipalOfferSummary) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "release_date" in value:
        out["ReleaseDate"] = value["release_date"]
    if "availability_end_date" in value:
        out["AvailabilityEndDate"] = value["availability_end_date"]
    if "buyer_accounts" in value:
        import capo_marketplace_catalog.types.principal_offer_buyer_accounts_list

        out["BuyerAccounts"] = (
            capo_marketplace_catalog.types.principal_offer_buyer_accounts_list.serialize_json(
                value["buyer_accounts"]
            )
        )
    if "state" in value:
        import capo_marketplace_catalog.types.principal_offer_state_string

        out["State"] = (
            capo_marketplace_catalog.types.principal_offer_state_string.serialize_json(
                value["state"]
            )
        )
    if "target_agreement_id" in value:
        out["TargetAgreementId"] = value["target_agreement_id"]
    if "target_agreement_intent" in value:
        import capo_marketplace_catalog.types.principal_offer_target_agreement_intent_string

        out["TargetAgreementIntent"] = (
            capo_marketplace_catalog.types.principal_offer_target_agreement_intent_string.serialize_json(
                value["target_agreement_intent"]
            )
        )
    if "acceptance_strategy" in value:
        import capo_marketplace_catalog.types.principal_offer_acceptance_strategy_string

        out["AcceptanceStrategy"] = (
            capo_marketplace_catalog.types.principal_offer_acceptance_strategy_string.serialize_json(
                value["acceptance_strategy"]
            )
        )
    return out


def deserialize_json(data: dict) -> PrincipalOfferSummary:
    out: PrincipalOfferSummary = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("ReleaseDate") is not None:
        out["release_date"] = data["ReleaseDate"]
    if data.get("AvailabilityEndDate") is not None:
        out["availability_end_date"] = data["AvailabilityEndDate"]
    if data.get("BuyerAccounts") is not None:
        import capo_marketplace_catalog.types.principal_offer_buyer_accounts_list

        out["buyer_accounts"] = (
            capo_marketplace_catalog.types.principal_offer_buyer_accounts_list.deserialize_json(
                data["BuyerAccounts"]
            )
        )
    if data.get("State") is not None:
        import capo_marketplace_catalog.types.principal_offer_state_string

        out["state"] = (
            capo_marketplace_catalog.types.principal_offer_state_string.deserialize_json(
                data["State"]
            )
        )
    if data.get("TargetAgreementId") is not None:
        out["target_agreement_id"] = data["TargetAgreementId"]
    if data.get("TargetAgreementIntent") is not None:
        import capo_marketplace_catalog.types.principal_offer_target_agreement_intent_string

        out["target_agreement_intent"] = (
            capo_marketplace_catalog.types.principal_offer_target_agreement_intent_string.deserialize_json(
                data["TargetAgreementIntent"]
            )
        )
    if data.get("AcceptanceStrategy") is not None:
        import capo_marketplace_catalog.types.principal_offer_acceptance_strategy_string

        out["acceptance_strategy"] = (
            capo_marketplace_catalog.types.principal_offer_acceptance_strategy_string.deserialize_json(
                data["AcceptanceStrategy"]
            )
        )
    return out
