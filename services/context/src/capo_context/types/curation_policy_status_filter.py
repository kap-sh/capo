"""Generated from Smithy shape ``com.amazonaws.context#CurationPolicyStatusFilter``."""

from typing import Literal, TypeAlias, cast

"""<p>The statuses ListCurationPolicies can filter on. Deleted policies are never listed.</p>"""
CurationPolicyStatusFilter: TypeAlias = Literal[
    "DRAFT",
    "ACTIVE",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CurationPolicyStatusFilter) -> str:
    return value


def deserialize_cbor(data: str) -> CurationPolicyStatusFilter:
    return cast(CurationPolicyStatusFilter, data)
