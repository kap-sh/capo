"""Generated from Smithy shape ``com.amazonaws.mailmanager#ArchiveStringEmailAttribute``."""

from typing import Literal, TypeAlias, cast

ArchiveStringEmailAttribute: TypeAlias = Literal[
    "TO",
    "FROM",
    "CC",
    "SUBJECT",
    "MESSAGE_ID",
    "IN_REPLY_TO",
    "REFERENCES",
    "REPLY_TO",
    "ENVELOPE_TO",
    "ENVELOPE_FROM",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ArchiveStringEmailAttribute) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> ArchiveStringEmailAttribute:
    return cast(ArchiveStringEmailAttribute, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ArchiveStringEmailAttribute) -> str:
    return value


def _deserialize_cbor(data: str) -> ArchiveStringEmailAttribute:
    return cast(ArchiveStringEmailAttribute, data)
