"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ManagedServicesSupportedService``."""

from typing import Literal, TypeAlias, cast

ManagedServicesSupportedService: TypeAlias = Literal[
    "MONITORING",
    "PATCHING",
    "SECURITY",
    "BACKUP_AND_DISASTER_RECOVERY",
    "FINANCIAL_OPERATIONS",
    "INFRASTRUCTURE_AS_CODE_AND_AUTOMATION",
    "WELL_ARCHITECTED",
    "ARTIFICIAL_INTELLIGENCE_AND_MACHINE_LEARNING_OPERATIONS",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ManagedServicesSupportedService) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> ManagedServicesSupportedService:
    return cast(ManagedServicesSupportedService, data)
