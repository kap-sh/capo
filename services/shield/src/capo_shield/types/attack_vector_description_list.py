"""Generated from Smithy shape ``com.amazonaws.shield#AttackVectorDescriptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_shield.types.attack_vector_description

AttackVectorDescriptionList: TypeAlias = list[
    "capo_shield.types.attack_vector_description.AttackVectorDescription"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AttackVectorDescriptionList:
    import capo_shield.types.attack_vector_description

    out: AttackVectorDescriptionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_shield.types.attack_vector_description._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AttackVectorDescriptionList:
    import capo_shield.types.attack_vector_description

    out: AttackVectorDescriptionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_shield.types.attack_vector_description._deserialize_cbor(item))
    return out
