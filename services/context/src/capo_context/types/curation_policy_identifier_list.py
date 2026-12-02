"""Generated from Smithy shape ``com.amazonaws.context#CurationPolicyIdentifierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.curation_policy_identifier

CurationPolicyIdentifierList: TypeAlias = list[
    "capo_context.types.curation_policy_identifier.CurationPolicyIdentifier"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CurationPolicyIdentifierList) -> list:
    return list(value)


def deserialize_cbor(data: list) -> CurationPolicyIdentifierList:
    return [item for item in data if item is not None]
