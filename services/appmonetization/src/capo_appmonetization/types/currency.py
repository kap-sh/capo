"""Generated from Smithy shape ``com.amazonaws.appmonetization#Currency``."""

from typing import Literal, TypeAlias, cast

"""The currency a monetary amount is denominated in."""
Currency: TypeAlias = Literal["USD",]


# --- restJson1 ser/de ---
def _serialize_json(value: Currency) -> str:
    return value


def _deserialize_json(data: str) -> Currency:
    return cast(Currency, data)
