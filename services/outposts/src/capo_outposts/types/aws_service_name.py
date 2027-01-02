"""Generated from Smithy shape ``com.amazonaws.outposts#AWSServiceName``."""

from typing import Literal, TypeAlias, cast

AWSServiceName: TypeAlias = Literal[
    "AWS",
    "EC2",
    "EKS",
    "ELASTICACHE",
    "ELB",
    "RDS",
    "ROUTE53",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AWSServiceName) -> str:
    return value


def _deserialize_json(data: str) -> AWSServiceName:
    return cast(AWSServiceName, data)
