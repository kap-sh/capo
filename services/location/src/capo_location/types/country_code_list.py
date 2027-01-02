"""Generated from Smithy shape ``com.amazonaws.location#CountryCodeList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_location.types.country_code3

CountryCodeList: TypeAlias = list["capo_location.types.country_code3.CountryCode3"]


# --- restJson1 ser/de ---
def _serialize_json(value: CountryCodeList) -> list:
    return list(value)


def _deserialize_json(data: list) -> CountryCodeList:
    return [item for item in data if item is not None]


def _redact_sensitive(value: CountryCodeList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
