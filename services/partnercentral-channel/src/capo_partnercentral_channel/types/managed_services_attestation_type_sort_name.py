"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ManagedServicesAttestationTypeSortName``."""

from typing import Literal, TypeAlias, cast

ManagedServicesAttestationTypeSortName: TypeAlias = Literal["UpdatedAt",]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ManagedServicesAttestationTypeSortName) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> ManagedServicesAttestationTypeSortName:
    return cast(ManagedServicesAttestationTypeSortName, data)
