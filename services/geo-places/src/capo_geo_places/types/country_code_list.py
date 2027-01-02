"""Generated from Smithy shape ``com.amazonaws.geoplaces#CountryCodeList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_places.types.country_code

CountryCodeList: TypeAlias = list["capo_geo_places.types.country_code.CountryCode"]


# --- restJson1 ser/de ---
def _serialize_json(value: CountryCodeList) -> list:
    return list(value)


def _redact_sensitive(value: CountryCodeList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
