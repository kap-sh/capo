"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ResaleAuthorizationFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.resale_authorization_availability_end_date_filter
    import capo_marketplace_catalog.types.resale_authorization_created_date_filter
    import capo_marketplace_catalog.types.resale_authorization_entity_id_filter
    import capo_marketplace_catalog.types.resale_authorization_issuer_account_id_filter
    import capo_marketplace_catalog.types.resale_authorization_last_modified_date_filter
    import capo_marketplace_catalog.types.resale_authorization_manufacturer_account_id_filter
    import capo_marketplace_catalog.types.resale_authorization_manufacturer_legal_name_filter
    import capo_marketplace_catalog.types.resale_authorization_name_filter
    import capo_marketplace_catalog.types.resale_authorization_offer_extended_status_filter
    import capo_marketplace_catalog.types.resale_authorization_product_id_filter
    import capo_marketplace_catalog.types.resale_authorization_product_name_filter
    import capo_marketplace_catalog.types.resale_authorization_reseller_account_id_filter
    import capo_marketplace_catalog.types.resale_authorization_reseller_legal_name_filter
    import capo_marketplace_catalog.types.resale_authorization_reseller_role_filter
    import capo_marketplace_catalog.types.resale_authorization_source_authorization_filter
    import capo_marketplace_catalog.types.resale_authorization_status_filter


class ResaleAuthorizationFilters(TypedDict, closed=True):
    entity_id: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_entity_id_filter.ResaleAuthorizationEntityIdFilter"
    ]
    """<p>Allows filtering on the <code>EntityId</code> of a ResaleAuthorization.</p>"""
    name: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_name_filter.ResaleAuthorizationNameFilter"
    ]
    """<p>Allows filtering on the <code>Name</code> of a ResaleAuthorization.</p>"""
    product_id: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_product_id_filter.ResaleAuthorizationProductIdFilter"
    ]
    """<p>Allows filtering on the <code>ProductId</code> of a ResaleAuthorization.</p>"""
    created_date: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_created_date_filter.ResaleAuthorizationCreatedDateFilter"
    ]
    """<p>Allows filtering on the <code>CreatedDate</code> of a ResaleAuthorization.</p>"""
    availability_end_date: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_availability_end_date_filter.ResaleAuthorizationAvailabilityEndDateFilter"
    ]
    """<p>Allows filtering on the <code>AvailabilityEndDate</code> of a ResaleAuthorization.</p>"""
    manufacturer_account_id: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_manufacturer_account_id_filter.ResaleAuthorizationManufacturerAccountIdFilter"
    ]
    """<p>Allows filtering on the <code>ManufacturerAccountId</code> of a ResaleAuthorization.</p>"""
    product_name: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_product_name_filter.ResaleAuthorizationProductNameFilter"
    ]
    """<p>Allows filtering on the <code>ProductName</code> of a ResaleAuthorization.</p>"""
    manufacturer_legal_name: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_manufacturer_legal_name_filter.ResaleAuthorizationManufacturerLegalNameFilter"
    ]
    """<p>Allows filtering on the <code>ManufacturerLegalName</code> of a ResaleAuthorization.</p>"""
    reseller_account_id: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_reseller_account_id_filter.ResaleAuthorizationResellerAccountIDFilter"
    ]
    """<p>Allows filtering on the <code>ResellerAccountID</code> of a ResaleAuthorization.</p>"""
    reseller_legal_name: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_reseller_legal_name_filter.ResaleAuthorizationResellerLegalNameFilter"
    ]
    """<p>Allows filtering on the <code>ResellerLegalName</code> of a ResaleAuthorization.</p>"""
    status: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_status_filter.ResaleAuthorizationStatusFilter"
    ]
    """<p>Allows filtering on the <code>Status</code> of a ResaleAuthorization.</p>"""
    offer_extended_status: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_offer_extended_status_filter.ResaleAuthorizationOfferExtendedStatusFilter"
    ]
    """<p>Allows filtering on the <code>OfferExtendedStatus</code> of a ResaleAuthorization.</p>"""
    last_modified_date: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_last_modified_date_filter.ResaleAuthorizationLastModifiedDateFilter"
    ]
    """<p>Allows filtering on the <code>LastModifiedDate</code> of a ResaleAuthorization.</p>"""
    reseller_role: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_reseller_role_filter.ResaleAuthorizationResellerRoleFilter"
    ]
    """<p>Allows filtering on the <code>ResellerRole</code> of a ResaleAuthorization.</p>"""
    source_authorization: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_source_authorization_filter.ResaleAuthorizationSourceAuthorizationFilter"
    ]
    """<p>Allows filtering on the <code>SourceAuthorization</code> of a ResaleAuthorization.</p>"""
    issuer_account_id: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_issuer_account_id_filter.ResaleAuthorizationIssuerAccountIdFilter"
    ]
    """<p>Allows filtering on the <code>IssuerAccountId</code> of a ResaleAuthorization.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ResaleAuthorizationFilters) -> dict:
    out: dict = {}
    if "entity_id" in value:
        import capo_marketplace_catalog.types.resale_authorization_entity_id_filter

        out["EntityId"] = (
            capo_marketplace_catalog.types.resale_authorization_entity_id_filter._serialize_json(
                value["entity_id"]
            )
        )
    if "name" in value:
        import capo_marketplace_catalog.types.resale_authorization_name_filter

        out["Name"] = (
            capo_marketplace_catalog.types.resale_authorization_name_filter._serialize_json(
                value["name"]
            )
        )
    if "product_id" in value:
        import capo_marketplace_catalog.types.resale_authorization_product_id_filter

        out["ProductId"] = (
            capo_marketplace_catalog.types.resale_authorization_product_id_filter._serialize_json(
                value["product_id"]
            )
        )
    if "created_date" in value:
        import capo_marketplace_catalog.types.resale_authorization_created_date_filter

        out["CreatedDate"] = (
            capo_marketplace_catalog.types.resale_authorization_created_date_filter._serialize_json(
                value["created_date"]
            )
        )
    if "availability_end_date" in value:
        import capo_marketplace_catalog.types.resale_authorization_availability_end_date_filter

        out["AvailabilityEndDate"] = (
            capo_marketplace_catalog.types.resale_authorization_availability_end_date_filter._serialize_json(
                value["availability_end_date"]
            )
        )
    if "manufacturer_account_id" in value:
        import capo_marketplace_catalog.types.resale_authorization_manufacturer_account_id_filter

        out["ManufacturerAccountId"] = (
            capo_marketplace_catalog.types.resale_authorization_manufacturer_account_id_filter._serialize_json(
                value["manufacturer_account_id"]
            )
        )
    if "product_name" in value:
        import capo_marketplace_catalog.types.resale_authorization_product_name_filter

        out["ProductName"] = (
            capo_marketplace_catalog.types.resale_authorization_product_name_filter._serialize_json(
                value["product_name"]
            )
        )
    if "manufacturer_legal_name" in value:
        import capo_marketplace_catalog.types.resale_authorization_manufacturer_legal_name_filter

        out["ManufacturerLegalName"] = (
            capo_marketplace_catalog.types.resale_authorization_manufacturer_legal_name_filter._serialize_json(
                value["manufacturer_legal_name"]
            )
        )
    if "reseller_account_id" in value:
        import capo_marketplace_catalog.types.resale_authorization_reseller_account_id_filter

        out["ResellerAccountID"] = (
            capo_marketplace_catalog.types.resale_authorization_reseller_account_id_filter._serialize_json(
                value["reseller_account_id"]
            )
        )
    if "reseller_legal_name" in value:
        import capo_marketplace_catalog.types.resale_authorization_reseller_legal_name_filter

        out["ResellerLegalName"] = (
            capo_marketplace_catalog.types.resale_authorization_reseller_legal_name_filter._serialize_json(
                value["reseller_legal_name"]
            )
        )
    if "status" in value:
        import capo_marketplace_catalog.types.resale_authorization_status_filter

        out["Status"] = (
            capo_marketplace_catalog.types.resale_authorization_status_filter._serialize_json(
                value["status"]
            )
        )
    if "offer_extended_status" in value:
        import capo_marketplace_catalog.types.resale_authorization_offer_extended_status_filter

        out["OfferExtendedStatus"] = (
            capo_marketplace_catalog.types.resale_authorization_offer_extended_status_filter._serialize_json(
                value["offer_extended_status"]
            )
        )
    if "last_modified_date" in value:
        import capo_marketplace_catalog.types.resale_authorization_last_modified_date_filter

        out["LastModifiedDate"] = (
            capo_marketplace_catalog.types.resale_authorization_last_modified_date_filter._serialize_json(
                value["last_modified_date"]
            )
        )
    if "reseller_role" in value:
        import capo_marketplace_catalog.types.resale_authorization_reseller_role_filter

        out["ResellerRole"] = (
            capo_marketplace_catalog.types.resale_authorization_reseller_role_filter._serialize_json(
                value["reseller_role"]
            )
        )
    if "source_authorization" in value:
        import capo_marketplace_catalog.types.resale_authorization_source_authorization_filter

        out["SourceAuthorization"] = (
            capo_marketplace_catalog.types.resale_authorization_source_authorization_filter._serialize_json(
                value["source_authorization"]
            )
        )
    if "issuer_account_id" in value:
        import capo_marketplace_catalog.types.resale_authorization_issuer_account_id_filter

        out["IssuerAccountId"] = (
            capo_marketplace_catalog.types.resale_authorization_issuer_account_id_filter._serialize_json(
                value["issuer_account_id"]
            )
        )
    return out
