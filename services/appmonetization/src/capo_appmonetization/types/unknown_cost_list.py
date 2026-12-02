"""Generated from Smithy shape ``com.amazonaws.appmonetization#UnknownCostList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.unknown_cost_name

UnknownCostList: TypeAlias = list[
    "capo_appmonetization.types.unknown_cost_name.UnknownCostName"
]


# --- restJson1 ser/de ---
def serialize_json(value: UnknownCostList) -> list:
    return list(value)


def deserialize_json(data: list) -> UnknownCostList:
    return [item for item in data if item is not None]


def redact_sensitive(value: UnknownCostList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
