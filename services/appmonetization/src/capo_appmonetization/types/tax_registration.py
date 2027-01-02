"""Generated from Smithy shape ``com.amazonaws.appmonetization#TaxRegistration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.address_state
    import capo_appmonetization.types.country_code
    import capo_appmonetization.types.tax_collection_type
    import capo_appmonetization.types.tax_locality_code
    import capo_appmonetization.types.tax_registration_id
    import capo_appmonetization.types.tax_registration_type


class TaxRegistration(TypedDict, closed=True):
    country_code: "capo_appmonetization.types.country_code.CountryCode"
    """The ISO 3166-1 alpha-2 country code."""
    state: NotRequired["capo_appmonetization.types.address_state.AddressState"]
    """The state or province code (for example, "NY" or "CA"). Required for US and CA."""
    collection_type: "capo_appmonetization.types.tax_collection_type.TaxCollectionType"
    """The country-specific collection type (for example, "state_sales_tax", "standard", or "simplified")."""
    registration_type: NotRequired[
        "capo_appmonetization.types.tax_registration_type.TaxRegistrationType"
    ]
    """Which tax this registration is for, or which entity identifier it carries (for example SALES_USE for a US state, VAT or GST elsewhere, FEDERAL_EIN for a US employer identification number). Optional."""
    registration_id: NotRequired[
        "capo_appmonetization.types.tax_registration_id.TaxRegistrationId"
    ]
    """The tax ID issued for this registration (permit number or tax registration number). Optional."""
    locality: NotRequired[
        "capo_appmonetization.types.tax_locality_code.TaxLocalityCode"
    ]
    """Jurisdiction below the state, as a code rather than a name: a FIPS code in the US, an IBGE code in Brazil. Requires state. Optional."""


# --- restJson1 ser/de ---
def _serialize_json(value: TaxRegistration) -> dict:
    out: dict = {}
    out["countryCode"] = value["country_code"]
    if "state" in value:
        out["state"] = value["state"]
    out["collectionType"] = value["collection_type"]
    if "registration_type" in value:
        import capo_appmonetization.types.tax_registration_type

        out["registrationType"] = (
            capo_appmonetization.types.tax_registration_type._serialize_json(
                value["registration_type"]
            )
        )
    if "registration_id" in value:
        out["registrationId"] = value["registration_id"]
    if "locality" in value:
        out["locality"] = value["locality"]
    return out


def _deserialize_json(data: dict) -> TaxRegistration:
    out: TaxRegistration = {}  # type: ignore[typeddict-item]
    if data.get("countryCode") is not None:
        out["country_code"] = data["countryCode"]
    else:
        out["country_code"] = ""
    if data.get("state") is not None:
        out["state"] = data["state"]
    if data.get("collectionType") is not None:
        out["collection_type"] = data["collectionType"]
    else:
        out["collection_type"] = ""
    if data.get("registrationType") is not None:
        import capo_appmonetization.types.tax_registration_type

        out["registration_type"] = (
            capo_appmonetization.types.tax_registration_type._deserialize_json(
                data["registrationType"]
            )
        )
    if data.get("registrationId") is not None:
        out["registration_id"] = data["registrationId"]
    if data.get("locality") is not None:
        out["locality"] = data["locality"]
    return out


def _redact_sensitive(value: TaxRegistration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "state" in value:
        out["state"] = "*** Sensitive Data Redacted ***"
    if "registration_id" in value:
        out["registration_id"] = "*** Sensitive Data Redacted ***"
    return out
