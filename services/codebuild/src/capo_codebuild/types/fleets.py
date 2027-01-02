"""Generated from Smithy shape ``com.amazonaws.codebuild#Fleets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codebuild.types.fleet

Fleets: TypeAlias = list["capo_codebuild.types.fleet.Fleet"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Fleets:
    import capo_codebuild.types.fleet

    out: Fleets = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codebuild.types.fleet._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> Fleets:
    import capo_codebuild.types.fleet

    out: Fleets = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codebuild.types.fleet._deserialize_cbor(item))
    return out
