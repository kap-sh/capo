"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticPersonaConfigurationErrorCode``."""

from typing import Literal, TypeAlias, cast

AgenticPersonaConfigurationErrorCode: TypeAlias = Literal["NOT_FOUND",]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> AgenticPersonaConfigurationErrorCode:
    return cast(AgenticPersonaConfigurationErrorCode, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> AgenticPersonaConfigurationErrorCode:
    return cast(AgenticPersonaConfigurationErrorCode, data)
