"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ResaleAuthorizationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.date_time_iso8601
    import capo_marketplace_catalog.types.resale_authorization_issuer_account_id_string
    import capo_marketplace_catalog.types.resale_authorization_manufacturer_account_id_string
    import capo_marketplace_catalog.types.resale_authorization_manufacturer_legal_name_string
    import capo_marketplace_catalog.types.resale_authorization_name_string
    import capo_marketplace_catalog.types.resale_authorization_offer_extended_status_string
    import capo_marketplace_catalog.types.resale_authorization_product_id_string
    import capo_marketplace_catalog.types.resale_authorization_product_name_string
    import capo_marketplace_catalog.types.resale_authorization_reseller_account_id_string
    import capo_marketplace_catalog.types.resale_authorization_reseller_legal_name_string
    import capo_marketplace_catalog.types.resale_authorization_reseller_role_string
    import capo_marketplace_catalog.types.resale_authorization_source_authorization_string
    import capo_marketplace_catalog.types.resale_authorization_status_string


class ResaleAuthorizationSummary(TypedDict, closed=True):
    name: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_name_string.ResaleAuthorizationNameString"
    ]
    """<p>The name of the ResaleAuthorization.</p>"""
    product_id: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_product_id_string.ResaleAuthorizationProductIdString"
    ]
    """<p>The product ID of the ResaleAuthorization.</p>"""
    product_name: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_product_name_string.ResaleAuthorizationProductNameString"
    ]
    """<p>The product name of the ResaleAuthorization.</p>"""
    manufacturer_account_id: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_manufacturer_account_id_string.ResaleAuthorizationManufacturerAccountIdString"
    ]
    """<p>The manufacturer account ID of the ResaleAuthorization.</p>"""
    manufacturer_legal_name: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_manufacturer_legal_name_string.ResaleAuthorizationManufacturerLegalNameString"
    ]
    """<p>The manufacturer legal name of the ResaleAuthorization.</p>"""
    reseller_account_id: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_reseller_account_id_string.ResaleAuthorizationResellerAccountIDString"
    ]
    """<p>The reseller account ID of the ResaleAuthorization.</p>"""
    reseller_legal_name: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_reseller_legal_name_string.ResaleAuthorizationResellerLegalNameString"
    ]
    """<p>The reseller legal name of the ResaleAuthorization</p>"""
    status: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_status_string.ResaleAuthorizationStatusString"
    ]
    """<p>The status of the ResaleAuthorization.</p>"""
    offer_extended_status: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_offer_extended_status_string.ResaleAuthorizationOfferExtendedStatusString"
    ]
    """<p>The offer extended status of the ResaleAuthorization</p>"""
    created_date: NotRequired[
        "capo_marketplace_catalog.types.date_time_iso8601.DateTimeISO8601"
    ]
    """<p>The created date of the ResaleAuthorization.</p>"""
    availability_end_date: NotRequired[
        "capo_marketplace_catalog.types.date_time_iso8601.DateTimeISO8601"
    ]
    """<p>The availability end date of the ResaleAuthorization.</p>"""
    reseller_role: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_reseller_role_string.ResaleAuthorizationResellerRoleString"
    ]
    """<p>The reseller role of the ResaleAuthorization.</p>"""
    source_authorization: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_source_authorization_string.ResaleAuthorizationSourceAuthorizationString"
    ]
    """<p>The source authorization of the ResaleAuthorization.</p>"""
    issuer_account_id: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_issuer_account_id_string.ResaleAuthorizationIssuerAccountIdString"
    ]
    """<p>The issuer account ID of the ResaleAuthorization.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResaleAuthorizationSummary:
    out: ResaleAuthorizationSummary = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("ProductId") is not None:
        out["product_id"] = data["ProductId"]
    if data.get("ProductName") is not None:
        out["product_name"] = data["ProductName"]
    if data.get("ManufacturerAccountId") is not None:
        out["manufacturer_account_id"] = data["ManufacturerAccountId"]
    if data.get("ManufacturerLegalName") is not None:
        out["manufacturer_legal_name"] = data["ManufacturerLegalName"]
    if data.get("ResellerAccountID") is not None:
        out["reseller_account_id"] = data["ResellerAccountID"]
    if data.get("ResellerLegalName") is not None:
        out["reseller_legal_name"] = data["ResellerLegalName"]
    if data.get("Status") is not None:
        import capo_marketplace_catalog.types.resale_authorization_status_string

        out["status"] = (
            capo_marketplace_catalog.types.resale_authorization_status_string._deserialize_json(
                data["Status"]
            )
        )
    if data.get("OfferExtendedStatus") is not None:
        out["offer_extended_status"] = data["OfferExtendedStatus"]
    if data.get("CreatedDate") is not None:
        out["created_date"] = data["CreatedDate"]
    if data.get("AvailabilityEndDate") is not None:
        out["availability_end_date"] = data["AvailabilityEndDate"]
    if data.get("ResellerRole") is not None:
        import capo_marketplace_catalog.types.resale_authorization_reseller_role_string

        out["reseller_role"] = (
            capo_marketplace_catalog.types.resale_authorization_reseller_role_string._deserialize_json(
                data["ResellerRole"]
            )
        )
    if data.get("SourceAuthorization") is not None:
        out["source_authorization"] = data["SourceAuthorization"]
    if data.get("IssuerAccountId") is not None:
        out["issuer_account_id"] = data["IssuerAccountId"]
    return out
