"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#InstancesHealthAttribute``."""

from typing import Literal, TypeAlias

InstancesHealthAttribute: TypeAlias = Literal[
    "HealthStatus",
    "Color",
    "Causes",
    "ApplicationMetrics",
    "RefreshedAt",
    "LaunchedAt",
    "System",
    "Deployment",
    "AvailabilityZone",
    "InstanceType",
    "All",
]


# --- awsQuery ser/de ---
def to_query_text(value: InstancesHealthAttribute) -> str:
    return value


def serialize_query(
    value: InstancesHealthAttribute, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))
