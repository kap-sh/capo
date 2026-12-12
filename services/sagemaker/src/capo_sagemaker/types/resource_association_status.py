"""Generated from Smithy shape ``com.amazonaws.sagemaker#ResourceAssociationStatus``."""

from typing import Literal, TypeAlias, cast

ResourceAssociationStatus: TypeAlias = Literal[
    "Pending",
    "Active",
    "Failed",
    "Deleting",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ResourceAssociationStatus) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> ResourceAssociationStatus:
    return cast(ResourceAssociationStatus, data)
