"""Generated from Smithy shape ``com.amazonaws.continuum#SupplyChainPolicyType``."""

from typing import Literal, TypeAlias, cast

"""<p>Ownership class used to filter ListSupplyChainPolicies.</p>"""
SupplyChainPolicyType: TypeAlias = Literal[
    "CUSTOMER_MANAGED",
    "SERVICE_MANAGED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SupplyChainPolicyType) -> str:
    return value


def _deserialize_json(data: str) -> SupplyChainPolicyType:
    return cast(SupplyChainPolicyType, data)
