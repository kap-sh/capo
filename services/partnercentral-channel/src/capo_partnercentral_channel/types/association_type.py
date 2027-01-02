"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#AssociationType``."""

from typing import Literal, TypeAlias, cast

AssociationType: TypeAlias = Literal[
    "DOWNSTREAM_SELLER",
    "END_CUSTOMER",
    "INTERNAL",
    "MANAGED_SERVICES_END_CUSTOMER",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AssociationType) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> AssociationType:
    return cast(AssociationType, data)
