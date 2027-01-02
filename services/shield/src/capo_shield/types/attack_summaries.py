"""Generated from Smithy shape ``com.amazonaws.shield#AttackSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_shield.types.attack_summary

AttackSummaries: TypeAlias = list["capo_shield.types.attack_summary.AttackSummary"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AttackSummaries:
    import capo_shield.types.attack_summary

    out: AttackSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_shield.types.attack_summary._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AttackSummaries:
    import capo_shield.types.attack_summary

    out: AttackSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_shield.types.attack_summary._deserialize_cbor(item))
    return out
