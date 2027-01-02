"""Generated from Smithy shape ``com.amazonaws.outposts#CountryCodeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.country_code

CountryCodeList: TypeAlias = list["capo_outposts.types.country_code.CountryCode"]


# --- restJson1 ser/de ---
def _serialize_json(value: CountryCodeList) -> list:
    return list(value)
