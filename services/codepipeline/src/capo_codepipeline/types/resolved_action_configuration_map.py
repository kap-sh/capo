"""Generated from Smithy shape ``com.amazonaws.codepipeline#ResolvedActionConfigurationMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codepipeline.types.string

ResolvedActionConfigurationMap: TypeAlias = dict[
    "capo_codepipeline.types.string.String", "capo_codepipeline.types.string.String"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResolvedActionConfigurationMap:
    out: ResolvedActionConfigurationMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ResolvedActionConfigurationMap:
    out: ResolvedActionConfigurationMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
