"""Generated from Smithy shape ``com.amazonaws.appmonetization#DeveloperAddress``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.address_city
    import capo_appmonetization.types.address_line
    import capo_appmonetization.types.address_state
    import capo_appmonetization.types.country_code
    import capo_appmonetization.types.postal_code


class DeveloperAddress(TypedDict, closed=True):
    street1: "capo_appmonetization.types.address_line.AddressLine"
    """The first line of the street address."""
    street2: NotRequired["capo_appmonetization.types.address_line.AddressLine"]
    """The second line of the street address."""
    city: "capo_appmonetization.types.address_city.AddressCity"
    """The city of the street address."""
    state: "capo_appmonetization.types.address_state.AddressState"
    """The state or province."""
    postal_code: "capo_appmonetization.types.postal_code.PostalCode"
    """The postal or ZIP code."""
    country: "capo_appmonetization.types.country_code.CountryCode"
    """The ISO 3166-1 alpha-2 country code."""


# --- restJson1 ser/de ---
def _serialize_json(value: DeveloperAddress) -> dict:
    out: dict = {}
    out["street1"] = value["street1"]
    if "street2" in value:
        out["street2"] = value["street2"]
    out["city"] = value["city"]
    out["state"] = value["state"]
    out["postalCode"] = value["postal_code"]
    out["country"] = value["country"]
    return out


def _deserialize_json(data: dict) -> DeveloperAddress:
    out: DeveloperAddress = {}  # type: ignore[typeddict-item]
    if data.get("street1") is not None:
        out["street1"] = data["street1"]
    else:
        out["street1"] = ""
    if data.get("street2") is not None:
        out["street2"] = data["street2"]
    if data.get("city") is not None:
        out["city"] = data["city"]
    else:
        out["city"] = ""
    if data.get("state") is not None:
        out["state"] = data["state"]
    else:
        out["state"] = ""
    if data.get("postalCode") is not None:
        out["postal_code"] = data["postalCode"]
    else:
        out["postal_code"] = ""
    if data.get("country") is not None:
        out["country"] = data["country"]
    else:
        out["country"] = ""
    return out


def _redact_sensitive(value: DeveloperAddress) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "street1" in value:
        out["street1"] = "*** Sensitive Data Redacted ***"
    if "street2" in value:
        out["street2"] = "*** Sensitive Data Redacted ***"
    if "city" in value:
        out["city"] = "*** Sensitive Data Redacted ***"
    if "state" in value:
        out["state"] = "*** Sensitive Data Redacted ***"
    if "postal_code" in value:
        out["postal_code"] = "*** Sensitive Data Redacted ***"
    return out
