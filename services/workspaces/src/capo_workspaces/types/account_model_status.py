"""Generated from Smithy shape ``com.amazonaws.workspaces#AccountModelStatus``."""

from typing import Literal, TypeAlias, cast

AccountModelStatus: TypeAlias = Literal["ASSOCIATED",]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> AccountModelStatus:
    return cast(AccountModelStatus, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> AccountModelStatus:
    return cast(AccountModelStatus, data)
