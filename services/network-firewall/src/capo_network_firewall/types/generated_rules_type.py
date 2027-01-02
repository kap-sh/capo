"""Generated from Smithy shape ``com.amazonaws.networkfirewall#GeneratedRulesType``."""

from typing import Literal, TypeAlias, cast

GeneratedRulesType: TypeAlias = Literal[
    "ALLOWLIST",
    "DENYLIST",
    "REJECTLIST",
    "ALERTLIST",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GeneratedRulesType) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> GeneratedRulesType:
    return cast(GeneratedRulesType, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GeneratedRulesType) -> str:
    return value


def _deserialize_cbor(data: str) -> GeneratedRulesType:
    return cast(GeneratedRulesType, data)
