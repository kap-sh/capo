"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#MpaOperation``."""

from typing import Literal, TypeAlias, cast

MpaOperation: TypeAlias = Literal["IMPORT_ROOT_PUBLIC_KEY_CERTIFICATE",]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: MpaOperation) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> MpaOperation:
    return cast(MpaOperation, data)
