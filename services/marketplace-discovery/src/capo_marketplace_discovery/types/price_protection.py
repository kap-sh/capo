"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#PriceProtection``."""

from typing import Literal, TypeAlias, cast

"""<p>Indicates whether price protection is enabled for a discount rule.</p> <dl> <dt>Enabled</dt> <dd> <p>Price protection is enabled.</p> </dd> <dt>Disabled</dt> <dd> <p>Price protection is disabled.</p> </dd> </dl>"""
PriceProtection: TypeAlias = Literal[
    "Enabled",
    "Disabled",
]


# --- restJson1 ser/de ---
def serialize_json(value: PriceProtection) -> str:
    return value


def deserialize_json(data: str) -> PriceProtection:
    return cast(PriceProtection, data)
