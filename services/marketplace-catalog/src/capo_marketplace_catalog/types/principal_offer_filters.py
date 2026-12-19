"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#PrincipalOfferFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.principal_offer_acceptance_strategy_filter
    import capo_marketplace_catalog.types.principal_offer_availability_end_date_filter
    import capo_marketplace_catalog.types.principal_offer_buyer_accounts_filter
    import capo_marketplace_catalog.types.principal_offer_entity_id_filter
    import capo_marketplace_catalog.types.principal_offer_last_modified_date_filter
    import capo_marketplace_catalog.types.principal_offer_name_filter
    import capo_marketplace_catalog.types.principal_offer_release_date_filter
    import capo_marketplace_catalog.types.principal_offer_state_filter
    import capo_marketplace_catalog.types.principal_offer_target_agreement_id_filter
    import capo_marketplace_catalog.types.principal_offer_target_agreement_intent_filter


class PrincipalOfferFilters(TypedDict, closed=True):
    entity_id: NotRequired[
        "capo_marketplace_catalog.types.principal_offer_entity_id_filter.PrincipalOfferEntityIdFilter"
    ]
    """<p>Allows filtering on <code>EntityId</code> of a principal offer.</p>"""
    name: NotRequired[
        "capo_marketplace_catalog.types.principal_offer_name_filter.PrincipalOfferNameFilter"
    ]
    """<p>Allows filtering on the <code>Name</code> of a principal offer.</p>"""
    release_date: NotRequired[
        "capo_marketplace_catalog.types.principal_offer_release_date_filter.PrincipalOfferReleaseDateFilter"
    ]
    """<p>Allows filtering on the <code>ReleaseDate</code> of a principal offer.</p>"""
    availability_end_date: NotRequired[
        "capo_marketplace_catalog.types.principal_offer_availability_end_date_filter.PrincipalOfferAvailabilityEndDateFilter"
    ]
    """<p>Allows filtering on the <code>AvailabilityEndDate</code> of a principal offer.</p>"""
    buyer_accounts: NotRequired[
        "capo_marketplace_catalog.types.principal_offer_buyer_accounts_filter.PrincipalOfferBuyerAccountsFilter"
    ]
    """<p>Allows filtering on the <code>BuyerAccounts</code> of a principal offer.</p>"""
    state: NotRequired[
        "capo_marketplace_catalog.types.principal_offer_state_filter.PrincipalOfferStateFilter"
    ]
    """<p>Allows filtering on the <code>State</code> of a principal offer.</p>"""
    last_modified_date: NotRequired[
        "capo_marketplace_catalog.types.principal_offer_last_modified_date_filter.PrincipalOfferLastModifiedDateFilter"
    ]
    """<p>Allows filtering on the <code>LastModifiedDate</code> of a principal offer.</p>"""
    target_agreement_id: NotRequired[
        "capo_marketplace_catalog.types.principal_offer_target_agreement_id_filter.PrincipalOfferTargetAgreementIdFilter"
    ]
    """<p>Allows filtering on the <code>TargetAgreementId</code> of a principal offer.</p>"""
    target_agreement_intent: NotRequired[
        "capo_marketplace_catalog.types.principal_offer_target_agreement_intent_filter.PrincipalOfferTargetAgreementIntentFilter"
    ]
    """<p>Allows filtering on the <code>TargetAgreementIntent</code> of a principal offer.</p>"""
    acceptance_strategy: NotRequired[
        "capo_marketplace_catalog.types.principal_offer_acceptance_strategy_filter.PrincipalOfferAcceptanceStrategyFilter"
    ]
    """<p>Allows filtering on the <code>AcceptanceStrategy</code> of a principal offer.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PrincipalOfferFilters) -> dict:
    out: dict = {}
    if "entity_id" in value:
        import capo_marketplace_catalog.types.principal_offer_entity_id_filter

        out["EntityId"] = (
            capo_marketplace_catalog.types.principal_offer_entity_id_filter.serialize_json(
                value["entity_id"]
            )
        )
    if "name" in value:
        import capo_marketplace_catalog.types.principal_offer_name_filter

        out["Name"] = (
            capo_marketplace_catalog.types.principal_offer_name_filter.serialize_json(
                value["name"]
            )
        )
    if "release_date" in value:
        import capo_marketplace_catalog.types.principal_offer_release_date_filter

        out["ReleaseDate"] = (
            capo_marketplace_catalog.types.principal_offer_release_date_filter.serialize_json(
                value["release_date"]
            )
        )
    if "availability_end_date" in value:
        import capo_marketplace_catalog.types.principal_offer_availability_end_date_filter

        out["AvailabilityEndDate"] = (
            capo_marketplace_catalog.types.principal_offer_availability_end_date_filter.serialize_json(
                value["availability_end_date"]
            )
        )
    if "buyer_accounts" in value:
        import capo_marketplace_catalog.types.principal_offer_buyer_accounts_filter

        out["BuyerAccounts"] = (
            capo_marketplace_catalog.types.principal_offer_buyer_accounts_filter.serialize_json(
                value["buyer_accounts"]
            )
        )
    if "state" in value:
        import capo_marketplace_catalog.types.principal_offer_state_filter

        out["State"] = (
            capo_marketplace_catalog.types.principal_offer_state_filter.serialize_json(
                value["state"]
            )
        )
    if "last_modified_date" in value:
        import capo_marketplace_catalog.types.principal_offer_last_modified_date_filter

        out["LastModifiedDate"] = (
            capo_marketplace_catalog.types.principal_offer_last_modified_date_filter.serialize_json(
                value["last_modified_date"]
            )
        )
    if "target_agreement_id" in value:
        import capo_marketplace_catalog.types.principal_offer_target_agreement_id_filter

        out["TargetAgreementId"] = (
            capo_marketplace_catalog.types.principal_offer_target_agreement_id_filter.serialize_json(
                value["target_agreement_id"]
            )
        )
    if "target_agreement_intent" in value:
        import capo_marketplace_catalog.types.principal_offer_target_agreement_intent_filter

        out["TargetAgreementIntent"] = (
            capo_marketplace_catalog.types.principal_offer_target_agreement_intent_filter.serialize_json(
                value["target_agreement_intent"]
            )
        )
    if "acceptance_strategy" in value:
        import capo_marketplace_catalog.types.principal_offer_acceptance_strategy_filter

        out["AcceptanceStrategy"] = (
            capo_marketplace_catalog.types.principal_offer_acceptance_strategy_filter.serialize_json(
                value["acceptance_strategy"]
            )
        )
    return out


def deserialize_json(data: dict) -> PrincipalOfferFilters:
    out: PrincipalOfferFilters = {}  # type: ignore[typeddict-item]
    if data.get("EntityId") is not None:
        import capo_marketplace_catalog.types.principal_offer_entity_id_filter

        out["entity_id"] = (
            capo_marketplace_catalog.types.principal_offer_entity_id_filter.deserialize_json(
                data["EntityId"]
            )
        )
    if data.get("Name") is not None:
        import capo_marketplace_catalog.types.principal_offer_name_filter

        out["name"] = (
            capo_marketplace_catalog.types.principal_offer_name_filter.deserialize_json(
                data["Name"]
            )
        )
    if data.get("ReleaseDate") is not None:
        import capo_marketplace_catalog.types.principal_offer_release_date_filter

        out["release_date"] = (
            capo_marketplace_catalog.types.principal_offer_release_date_filter.deserialize_json(
                data["ReleaseDate"]
            )
        )
    if data.get("AvailabilityEndDate") is not None:
        import capo_marketplace_catalog.types.principal_offer_availability_end_date_filter

        out["availability_end_date"] = (
            capo_marketplace_catalog.types.principal_offer_availability_end_date_filter.deserialize_json(
                data["AvailabilityEndDate"]
            )
        )
    if data.get("BuyerAccounts") is not None:
        import capo_marketplace_catalog.types.principal_offer_buyer_accounts_filter

        out["buyer_accounts"] = (
            capo_marketplace_catalog.types.principal_offer_buyer_accounts_filter.deserialize_json(
                data["BuyerAccounts"]
            )
        )
    if data.get("State") is not None:
        import capo_marketplace_catalog.types.principal_offer_state_filter

        out["state"] = (
            capo_marketplace_catalog.types.principal_offer_state_filter.deserialize_json(
                data["State"]
            )
        )
    if data.get("LastModifiedDate") is not None:
        import capo_marketplace_catalog.types.principal_offer_last_modified_date_filter

        out["last_modified_date"] = (
            capo_marketplace_catalog.types.principal_offer_last_modified_date_filter.deserialize_json(
                data["LastModifiedDate"]
            )
        )
    if data.get("TargetAgreementId") is not None:
        import capo_marketplace_catalog.types.principal_offer_target_agreement_id_filter

        out["target_agreement_id"] = (
            capo_marketplace_catalog.types.principal_offer_target_agreement_id_filter.deserialize_json(
                data["TargetAgreementId"]
            )
        )
    if data.get("TargetAgreementIntent") is not None:
        import capo_marketplace_catalog.types.principal_offer_target_agreement_intent_filter

        out["target_agreement_intent"] = (
            capo_marketplace_catalog.types.principal_offer_target_agreement_intent_filter.deserialize_json(
                data["TargetAgreementIntent"]
            )
        )
    if data.get("AcceptanceStrategy") is not None:
        import capo_marketplace_catalog.types.principal_offer_acceptance_strategy_filter

        out["acceptance_strategy"] = (
            capo_marketplace_catalog.types.principal_offer_acceptance_strategy_filter.deserialize_json(
                data["AcceptanceStrategy"]
            )
        )
    return out
