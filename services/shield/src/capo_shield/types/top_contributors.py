"""Generated from Smithy shape ``com.amazonaws.shield#TopContributors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_shield.types.contributor

TopContributors: TypeAlias = list["capo_shield.types.contributor.Contributor"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TopContributors:
    import capo_shield.types.contributor

    out: TopContributors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_shield.types.contributor._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> TopContributors:
    import capo_shield.types.contributor

    out: TopContributors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_shield.types.contributor._deserialize_cbor(item))
    return out
