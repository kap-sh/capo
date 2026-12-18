"""Generated from Smithy shape ``com.amazonaws.appmonetization#UpdateAppPaymentRegistrationRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.developer_address
    import capo_appmonetization.types.email
    import capo_appmonetization.types.invoice_logo
    import capo_appmonetization.types.legal_name
    import capo_appmonetization.types.payment_registration_id
    import capo_appmonetization.types.request_scope
    import capo_appmonetization.types.seller_display_name
    import capo_appmonetization.types.support_phone
    import capo_appmonetization.types.tax_registration_list
    import capo_appmonetization.types.tax_registration_number


class UpdateAppPaymentRegistrationRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app whose payment registration is updated."""
    payment_registration_id: NotRequired[
        "capo_appmonetization.types.payment_registration_id.PaymentRegistrationId"
    ]
    """Binds the app to this payment registration, owned by the caller, or rebinds it from another one. Cannot be combined with legal-detail or contact members. Naming the registration the app already holds succeeds without a write."""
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
    email: NotRequired["capo_appmonetization.types.email.Email"]
    """Your primary contact email for this registration, distinct from supportEmail (the address shown to customers)."""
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
    scope: "capo_appmonetization.types.request_scope.RequestScope"
    """Required. The environment: live or sandbox."""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateAppPaymentRegistrationRequest) -> dict:
    out: dict = {}
    if "payment_registration_id" in value:
        out["paymentRegistrationId"] = value["payment_registration_id"]
    if "legal_name" in value:
        out["legalName"] = value["legal_name"]
    if "developer_address" in value:
        import capo_appmonetization.types.developer_address

        out["developerAddress"] = (
            capo_appmonetization.types.developer_address.serialize_json(
                value["developer_address"]
            )
        )
    if "tax_registration_number" in value:
        out["taxRegistrationNumber"] = value["tax_registration_number"]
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

        out["invoiceLogo"] = capo_appmonetization.types.invoice_logo.serialize_json(
            value["invoice_logo"]
        )
    if "tax_registrations" in value:
        import capo_appmonetization.types.tax_registration_list

        out["taxRegistrations"] = (
            capo_appmonetization.types.tax_registration_list.serialize_json(
                value["tax_registrations"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateAppPaymentRegistrationRequest:
    out: UpdateAppPaymentRegistrationRequest = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("paymentRegistrationId") is not None:
        out["payment_registration_id"] = data["paymentRegistrationId"]
    if data.get("legalName") is not None:
        out["legal_name"] = data["legalName"]
    if data.get("developerAddress") is not None:
        import capo_appmonetization.types.developer_address

        out["developer_address"] = (
            capo_appmonetization.types.developer_address.deserialize_json(
                data["developerAddress"]
            )
        )
    if data.get("taxRegistrationNumber") is not None:
        out["tax_registration_number"] = data["taxRegistrationNumber"]
    if data.get("email") is not None:
        out["email"] = data["email"]
    if data.get("supportEmail") is not None:
        out["support_email"] = data["supportEmail"]
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("supportPhone") is not None:
        out["support_phone"] = data["supportPhone"]
    if data.get("invoiceLogo") is not None:
        import capo_appmonetization.types.invoice_logo

        out["invoice_logo"] = capo_appmonetization.types.invoice_logo.deserialize_json(
            data["invoiceLogo"]
        )
    if data.get("taxRegistrations") is not None:
        import capo_appmonetization.types.tax_registration_list

        out["tax_registrations"] = (
            capo_appmonetization.types.tax_registration_list.deserialize_json(
                data["taxRegistrations"]
            )
        )
    if data.get("scope") is not None:
        import capo_appmonetization.types.request_scope

        out["scope"] = capo_appmonetization.types.request_scope.deserialize_json(
            data["scope"]
        )
    else:
        import typing

        out["scope"] = typing.cast(
            "capo_appmonetization.types.request_scope.RequestScope", ""
        )
    return out


def redact_sensitive(value: UpdateAppPaymentRegistrationRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "legal_name" in value:
        out["legal_name"] = "*** Sensitive Data Redacted ***"
    if "developer_address" in value:
        import capo_appmonetization.types.developer_address

        out["developer_address"] = (
            capo_appmonetization.types.developer_address.redact_sensitive(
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
            capo_appmonetization.types.tax_registration_list.redact_sensitive(
                value["tax_registrations"]
            )
        )
    return out
