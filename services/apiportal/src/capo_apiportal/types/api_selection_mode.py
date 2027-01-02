"""Generated from Smithy shape ``com.amazonaws.apiportal#ApiSelectionMode``."""

from typing import Literal, TypeAlias, cast

"""How a product's member Managed APIs are chosen. CUSTOM - the customer associates and disassociates Managed APIs explicitly. RULE_BASED - membership is derived from ruleFilters: every Managed API in the account that matches is associated, and nothing else is. BatchAssociateManagedApi and BatchDisassociateManagedApi are rejected for these products. Fixed at create time. UpdateProduct cannot change the mode of an existing product."""
ApiSelectionMode: TypeAlias = Literal[
    "CUSTOM",
    "RULE_BASED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ApiSelectionMode) -> str:
    return value


def _deserialize_json(data: str) -> ApiSelectionMode:
    return cast(ApiSelectionMode, data)
