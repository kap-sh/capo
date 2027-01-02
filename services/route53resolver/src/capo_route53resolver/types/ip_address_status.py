"""Generated from Smithy shape ``com.amazonaws.route53resolver#IpAddressStatus``."""

from typing import Literal, TypeAlias, cast

IpAddressStatus: TypeAlias = Literal[
    "CREATING",
    "FAILED_CREATION",
    "FAILED_CREATION_INSUFFICIENT_EC2_CAPACITY_IN_OUTPOST",
    "ATTACHING",
    "ATTACHED",
    "REMAP_DETACHING",
    "REMAP_ATTACHING",
    "DETACHING",
    "FAILED_RESOURCE_GONE",
    "DELETING",
    "DELETE_FAILED_FAS_EXPIRED",
    "UPDATING",
    "UPDATE_FAILED",
    "ISOLATED",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> IpAddressStatus:
    return cast(IpAddressStatus, data)
