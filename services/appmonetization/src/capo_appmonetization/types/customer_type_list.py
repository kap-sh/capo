"""Generated from Smithy shape ``com.amazonaws.appmonetization#CustomerTypeList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.customer_type

CustomerTypeList: TypeAlias = list[
    "capo_appmonetization.types.customer_type.CustomerType"
]


# --- restJson1 ser/de ---
def serialize_json(value: CustomerTypeList) -> list:
    import capo_appmonetization.types.customer_type

    out: list = []
    for item in value:
        out.append(capo_appmonetization.types.customer_type.serialize_json(item))
    return out


def deserialize_json(data: list) -> CustomerTypeList:
    import capo_appmonetization.types.customer_type

    out: CustomerTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appmonetization.types.customer_type.deserialize_json(item))
    return out


def redact_sensitive(value: CustomerTypeList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
