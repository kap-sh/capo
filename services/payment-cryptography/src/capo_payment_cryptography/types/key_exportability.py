"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#KeyExportability``."""

from typing import Literal, TypeAlias

KeyExportability: TypeAlias = Literal[
    "EXPORTABLE",
    "NON_EXPORTABLE",
    "SENSITIVE",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: KeyExportability) -> str:
    return value
