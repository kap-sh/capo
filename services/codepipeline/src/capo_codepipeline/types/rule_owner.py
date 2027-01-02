"""Generated from Smithy shape ``com.amazonaws.codepipeline#RuleOwner``."""

from typing import Literal, TypeAlias, cast

RuleOwner: TypeAlias = Literal["AWS",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RuleOwner) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> RuleOwner:
    return cast(RuleOwner, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RuleOwner) -> str:
    return value


def _deserialize_cbor(data: str) -> RuleOwner:
    return cast(RuleOwner, data)
