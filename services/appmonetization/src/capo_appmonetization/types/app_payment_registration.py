"""Generated from Smithy shape ``com.amazonaws.appmonetization#AppPaymentRegistration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.additional_app_eligibility
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.app_payment_registration_status
    import capo_appmonetization.types.business_type
    import capo_appmonetization.types.developer_address
    import capo_appmonetization.types.email
    import capo_appmonetization.types.legal_name
    import capo_appmonetization.types.payment_registration_id
    import capo_appmonetization.types.payment_registration_status
    import capo_appmonetization.types.seller_display_name
    import capo_appmonetization.types.support_phone
    import capo_appmonetization.types.tax_registration_list
    import capo_appmonetization.types.tax_registration_number
    import capo_appmonetization.types.timestamp


class AppPaymentRegistration(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app this registration belongs to."""
    status: "capo_appmonetization.types.app_payment_registration_status.AppPaymentRegistrationStatus"
    """The onboarding status of the payment registration for this app (ACTIVE, PENDING, or FAILED)."""
    payment_registration_id: NotRequired[
        "capo_appmonetization.types.payment_registration_id.PaymentRegistrationId"
    ]
    """The payment registration the app is bound to. Pass it to UpdateAppPaymentRegistration on another app to bind that app to the same registration. Absent if the app uses a payment registration created before registrations could be shared."""
    payment_registration_status: NotRequired[
        "capo_appmonetization.types.payment_registration_status.PaymentRegistrationStatus"
    ]
    """The onboarding status of this app's payment registration. It has the same value as `status`. Present exactly when `paymentRegistrationId` is."""
    additional_app_eligibility: NotRequired[
        "capo_appmonetization.types.additional_app_eligibility.AdditionalAppEligibility"
    ]
    """Whether a further app may bind to the app's payment registration, and if not, why. Present exactly when paymentRegistrationId is."""
    legal_name: NotRequired["capo_appmonetization.types.legal_name.LegalName"]
    """The seller's registered legal name."""
    developer_address: NotRequired[
        "capo_appmonetization.types.developer_address.DeveloperAddress"
    ]
    """The seller's postal address."""
    tax_registration_number: NotRequired[
        "capo_appmonetization.types.tax_registration_number.TaxRegistrationNumber"
    ]
    """The seller's tax registration number (for example, VAT, GST, or EIN)."""
    business_type: NotRequired["capo_appmonetization.types.business_type.BusinessType"]
    """Whether the seller registered as an individual or a registered business."""
    email: NotRequired["capo_appmonetization.types.email.Email"]
    """The seller's primary contact email, read from the seller profile."""
    support_email: NotRequired["capo_appmonetization.types.email.Email"]
    """The seller's support email address, displayed in the invoice footer."""
    display_name: NotRequired[
        "capo_appmonetization.types.seller_display_name.SellerDisplayName"
    ]
    """Customer-facing name (doing-business-as) shown to buyers on invoices, read from the seller profile."""
    support_phone: NotRequired["capo_appmonetization.types.support_phone.SupportPhone"]
    """Customer-facing support phone number, read from the seller profile."""
    tax_registrations: NotRequired[
        "capo_appmonetization.types.tax_registration_list.TaxRegistrationList"
    ]
    """The jurisdictions where the seller is registered to collect tax."""
    created_at: NotRequired["capo_appmonetization.types.timestamp.Timestamp"]
    """The time the payment registration was created."""
    updated_at: NotRequired["capo_appmonetization.types.timestamp.Timestamp"]
    """The time the payment registration was last updated."""


# --- restJson1 ser/de ---
def serialize_json(value: AppPaymentRegistration) -> dict:
    out: dict = {}
    out["appId"] = value["app_id"]
    import capo_appmonetization.types.app_payment_registration_status

    out["status"] = (
        capo_appmonetization.types.app_payment_registration_status.serialize_json(
            value["status"]
        )
    )
    if "payment_registration_id" in value:
        out["paymentRegistrationId"] = value["payment_registration_id"]
    if "payment_registration_status" in value:
        import capo_appmonetization.types.payment_registration_status

        out["paymentRegistrationStatus"] = (
            capo_appmonetization.types.payment_registration_status.serialize_json(
                value["payment_registration_status"]
            )
        )
    if "additional_app_eligibility" in value:
        import capo_appmonetization.types.additional_app_eligibility

        out["additionalAppEligibility"] = (
            capo_appmonetization.types.additional_app_eligibility.serialize_json(
                value["additional_app_eligibility"]
            )
        )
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
    if "business_type" in value:
        import capo_appmonetization.types.business_type

        out["businessType"] = capo_appmonetization.types.business_type.serialize_json(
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
    if "tax_registrations" in value:
        import capo_appmonetization.types.tax_registration_list

        out["taxRegistrations"] = (
            capo_appmonetization.types.tax_registration_list.serialize_json(
                value["tax_registrations"]
            )
        )
    if "created_at" in value:
        import capo_appmonetization.types.timestamp

        out["createdAt"] = capo_appmonetization.types.timestamp.serialize_json(
            value["created_at"]
        )
    if "updated_at" in value:
        import capo_appmonetization.types.timestamp

        out["updatedAt"] = capo_appmonetization.types.timestamp.serialize_json(
            value["updated_at"]
        )
    return out


def deserialize_json(data: dict) -> AppPaymentRegistration:
    out: AppPaymentRegistration = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("status") is not None:
        import capo_appmonetization.types.app_payment_registration_status

        out["status"] = (
            capo_appmonetization.types.app_payment_registration_status.deserialize_json(
                data["status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_appmonetization.types.app_payment_registration_status.AppPaymentRegistrationStatus",
            "",
        )
    if data.get("paymentRegistrationId") is not None:
        out["payment_registration_id"] = data["paymentRegistrationId"]
    if data.get("paymentRegistrationStatus") is not None:
        import capo_appmonetization.types.payment_registration_status

        out["payment_registration_status"] = (
            capo_appmonetization.types.payment_registration_status.deserialize_json(
                data["paymentRegistrationStatus"]
            )
        )
    if data.get("additionalAppEligibility") is not None:
        import capo_appmonetization.types.additional_app_eligibility

        out["additional_app_eligibility"] = (
            capo_appmonetization.types.additional_app_eligibility.deserialize_json(
                data["additionalAppEligibility"]
            )
        )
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
    if data.get("businessType") is not None:
        import capo_appmonetization.types.business_type

        out["business_type"] = (
            capo_appmonetization.types.business_type.deserialize_json(
                data["businessType"]
            )
        )
    if data.get("email") is not None:
        out["email"] = data["email"]
    if data.get("supportEmail") is not None:
        out["support_email"] = data["supportEmail"]
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("supportPhone") is not None:
        out["support_phone"] = data["supportPhone"]
    if data.get("taxRegistrations") is not None:
        import capo_appmonetization.types.tax_registration_list

        out["tax_registrations"] = (
            capo_appmonetization.types.tax_registration_list.deserialize_json(
                data["taxRegistrations"]
            )
        )
    if data.get("createdAt") is not None:
        import capo_appmonetization.types.timestamp

        out["created_at"] = capo_appmonetization.types.timestamp.deserialize_json(
            data["createdAt"]
        )
    if data.get("updatedAt") is not None:
        import capo_appmonetization.types.timestamp

        out["updated_at"] = capo_appmonetization.types.timestamp.deserialize_json(
            data["updatedAt"]
        )
    return out


def redact_sensitive(value: AppPaymentRegistration) -> dict[str, Any]:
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
    if "tax_registrations" in value:
        import capo_appmonetization.types.tax_registration_list

        out["tax_registrations"] = (
            capo_appmonetization.types.tax_registration_list.redact_sensitive(
                value["tax_registrations"]
            )
        )
    return out
