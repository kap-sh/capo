"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#ZkaMacAlgorithm``."""

from typing import Literal, TypeAlias

ZkaMacAlgorithm: TypeAlias = Literal["ISO9797_ALGORITHM3",]


# --- restJson1 ser/de ---
def _serialize_json(value: ZkaMacAlgorithm) -> str:
    return value
