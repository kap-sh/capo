"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#OrganizationRuleModeSourceType``."""

from typing import Literal, TypeAlias, cast

OrganizationRuleModeSourceType: TypeAlias = Literal[
    "Applied",
    "Inherited",
    "Direct",
    "Default",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> OrganizationRuleModeSourceType:
    return cast(OrganizationRuleModeSourceType, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> OrganizationRuleModeSourceType:
    return cast(OrganizationRuleModeSourceType, data)
