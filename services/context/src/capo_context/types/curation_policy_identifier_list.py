"""Generated from Smithy shape ``com.amazonaws.context#CurationPolicyIdentifierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.curation_policy_identifier

CurationPolicyIdentifierList: TypeAlias = list[
    "capo_context.types.curation_policy_identifier.CurationPolicyIdentifier"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CurationPolicyIdentifierList) -> list:
    return list(value)
