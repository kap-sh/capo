"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#ZkaMacAlgorithm``."""

from typing import Literal, TypeAlias, cast

ZkaMacAlgorithm: TypeAlias = Literal["ISO9797_ALGORITHM3",]


# --- restJson1 ser/de ---
def serialize_json(value: ZkaMacAlgorithm) -> str:
    return value


def deserialize_json(data: str) -> ZkaMacAlgorithm:
    return cast(ZkaMacAlgorithm, data)
