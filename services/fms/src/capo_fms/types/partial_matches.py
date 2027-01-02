"""Generated from Smithy shape ``com.amazonaws.fms#PartialMatches``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fms.types.partial_match

PartialMatches: TypeAlias = list["capo_fms.types.partial_match.PartialMatch"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PartialMatches:
    import capo_fms.types.partial_match

    out: PartialMatches = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fms.types.partial_match._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> PartialMatches:
    import capo_fms.types.partial_match

    out: PartialMatches = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fms.types.partial_match._deserialize_cbor(item))
    return out
