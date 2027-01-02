"""Generated from Smithy shape ``com.amazonaws.appmonetization#CreateAppPaymentRegistrationRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.business_type
    import capo_appmonetization.types.client_token
    import capo_appmonetization.types.developer_address
    import capo_appmonetization.types.email
    import capo_appmonetization.types.invoice_logo
    import capo_appmonetization.types.legal_name
    import capo_appmonetization.types.request_scope
    import capo_appmonetization.types.seller_display_name
    import capo_appmonetization.types.support_phone
    import capo_appmonetization.types.tax_registration_list
    import capo_appmonetization.types.tax_registration_number
    import capo_appmonetization.types.url


class CreateAppPaymentRegistrationRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app being registered for payment."""
    legal_name: NotRequired["capo_appmonetization.types.legal_name.LegalName"]
    """Your registered legal name."""
    developer_address: NotRequired[
        "capo_appmonetization.types.developer_address.DeveloperAddress"
    ]
    """Your business address."""
    tax_registration_number: NotRequired[
        "capo_appmonetization.types.tax_registration_number.TaxRegistrationNumber"
    ]
    """Your tax registration number (for example, VAT, GST, or EIN)."""
    business_type: NotRequired["capo_appmonetization.types.business_type.BusinessType"]
    """Whether the seller is an individual or a registered business."""
    email: NotRequired["capo_appmonetization.types.email.Email"]
    """Your primary contact email for this registration, distinct from supportEmail (the address shown to customers). If you omit it, AWS App Monetization uses supportEmail."""
    support_email: NotRequired["capo_appmonetization.types.email.Email"]
    """Your support email address, displayed in the invoice footer."""
    display_name: NotRequired[
        "capo_appmonetization.types.seller_display_name.SellerDisplayName"
    ]
    """Customer-facing name (doing-business-as) shown to buyers on invoices, distinct from legalName."""
    support_phone: NotRequired["capo_appmonetization.types.support_phone.SupportPhone"]
    """Customer-facing support phone number shown to buyers on invoices."""
    invoice_logo: NotRequired["capo_appmonetization.types.invoice_logo.InvoiceLogo"]
    """Logo printed on the seller's invoices: raw PNG or JPEG bytes, up to 100 KiB. The image type is detected from the bytes. Write-only: the logo is not returned by GetAppPaymentRegistration."""
    tax_registrations: NotRequired[
        "capo_appmonetization.types.tax_registration_list.TaxRegistrationList"
    ]
    """The jurisdictions where the seller is registered to collect tax."""
    return_url: "capo_appmonetization.types.url.Url"
    """The URL the seller's browser is redirected to after completing hosted registration."""
    refresh_url: "capo_appmonetization.types.url.Url"
    """The URL the seller's browser is redirected to if the hosted registration session expires."""
    client_token: NotRequired["capo_appmonetization.types.client_token.ClientToken"]
    """A unique, case-sensitive identifier to ensure that the operation completes no more than one time."""
    scope: "capo_appmonetization.types.request_scope.RequestScope"
    """Required. The environment: live or sandbox."""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateAppPaymentRegistrationRequest) -> dict:
    out: dict = {}
    if "legal_name" in value:
        out["legalName"] = value["legal_name"]
    if "developer_address" in value:
        import capo_appmonetization.types.developer_address

        out["developerAddress"] = (
            capo_appmonetization.types.developer_address._serialize_json(
                value["developer_address"]
            )
        )
    if "tax_registration_number" in value:
        out["taxRegistrationNumber"] = value["tax_registration_number"]
    if "business_type" in value:
        import capo_appmonetization.types.business_type

        out["businessType"] = capo_appmonetization.types.business_type._serialize_json(
            value["business_type"]
        )
    if "email" in value:
        out["email"] = value["email"]
    if "support_email" in value:
        out["supportEmail"] = value["support_email"]
    if "display_name" in value:
        out["displayName"] = value["display_name"]
    if "support_phone" in value:
        out["supportPhone"] = value["support_phone"]
    if "invoice_logo" in value:
        import capo_appmonetization.types.invoice_logo

        out["invoiceLogo"] = capo_appmonetization.types.invoice_logo._serialize_json(
            value["invoice_logo"]
        )
    if "tax_registrations" in value:
        import capo_appmonetization.types.tax_registration_list

        out["taxRegistrations"] = (
            capo_appmonetization.types.tax_registration_list._serialize_json(
                value["tax_registrations"]
            )
        )
    out["returnUrl"] = value["return_url"]
    out["refreshUrl"] = value["refresh_url"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def _redact_sensitive(value: CreateAppPaymentRegistrationRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "legal_name" in value:
        out["legal_name"] = "*** Sensitive Data Redacted ***"
    if "developer_address" in value:
        import capo_appmonetization.types.developer_address

        out["developer_address"] = (
            capo_appmonetization.types.developer_address._redact_sensitive(
                value["developer_address"]
            )
        )
    if "tax_registration_number" in value:
        out["tax_registration_number"] = "*** Sensitive Data Redacted ***"
    if "email" in value:
        out["email"] = "*** Sensitive Data Redacted ***"
    if "support_email" in value:
        out["support_email"] = "*** Sensitive Data Redacted ***"
    if "display_name" in value:
        out["display_name"] = "*** Sensitive Data Redacted ***"
    if "support_phone" in value:
        out["support_phone"] = "*** Sensitive Data Redacted ***"
    if "invoice_logo" in value:
        out["invoice_logo"] = "*** Sensitive Data Redacted ***"
    if "tax_registrations" in value:
        import capo_appmonetization.types.tax_registration_list

        out["tax_registrations"] = (
            capo_appmonetization.types.tax_registration_list._redact_sensitive(
                value["tax_registrations"]
            )
        )
    return out
