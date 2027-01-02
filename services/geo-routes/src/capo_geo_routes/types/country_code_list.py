"""Generated from Smithy shape ``com.amazonaws.georoutes#CountryCodeList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.country_code

CountryCodeList: TypeAlias = list["capo_geo_routes.types.country_code.CountryCode"]


# --- restJson1 ser/de ---
def _serialize_json(value: CountryCodeList) -> list:
    return list(value)


def _redact_sensitive(value: CountryCodeList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
