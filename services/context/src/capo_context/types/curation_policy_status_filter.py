"""Generated from Smithy shape ``com.amazonaws.context#CurationPolicyStatusFilter``."""

from typing import Literal, TypeAlias

"""<p>The statuses ListCurationPolicies can filter on. Deleted policies are never listed.</p>"""
CurationPolicyStatusFilter: TypeAlias = Literal[
    "DRAFT",
    "ACTIVE",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CurationPolicyStatusFilter) -> str:
    return value
