"""Generated from Smithy shape ``com.amazonaws.comprehendmedical#RxNormTraitName``."""

from typing import Literal, TypeAlias, cast

RxNormTraitName: TypeAlias = Literal[
    "NEGATION",
    "PAST_HISTORY",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> RxNormTraitName:
    return cast(RxNormTraitName, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> RxNormTraitName:
    return cast(RxNormTraitName, data)
