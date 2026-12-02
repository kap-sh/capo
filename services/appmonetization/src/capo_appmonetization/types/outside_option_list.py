"""Generated from Smithy shape ``com.amazonaws.appmonetization#OutsideOptionList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.outside_option

OutsideOptionList: TypeAlias = list[
    "capo_appmonetization.types.outside_option.OutsideOption"
]


# --- restJson1 ser/de ---
def serialize_json(value: OutsideOptionList) -> list:
    import capo_appmonetization.types.outside_option

    out: list = []
    for item in value:
        out.append(capo_appmonetization.types.outside_option.serialize_json(item))
    return out


def deserialize_json(data: list) -> OutsideOptionList:
    import capo_appmonetization.types.outside_option

    out: OutsideOptionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appmonetization.types.outside_option.deserialize_json(item))
    return out


def redact_sensitive(value: OutsideOptionList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
