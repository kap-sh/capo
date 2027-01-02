"""Generated from Smithy shape ``com.amazonaws.applicationinsights#ResolutionMethod``."""

from typing import Literal, TypeAlias, cast

ResolutionMethod: TypeAlias = Literal[
    "MANUAL",
    "AUTOMATIC",
    "UNRESOLVED",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> ResolutionMethod:
    return cast(ResolutionMethod, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> ResolutionMethod:
    return cast(ResolutionMethod, data)
