"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#EnvironmentHealthAttribute``."""

from typing import Literal, TypeAlias

EnvironmentHealthAttribute: TypeAlias = Literal[
    "Status",
    "Color",
    "Causes",
    "ApplicationMetrics",
    "InstancesHealth",
    "All",
    "HealthStatus",
    "RefreshedAt",
]


# --- awsQuery ser/de ---
def to_query_text(value: EnvironmentHealthAttribute) -> str:
    return value


def serialize_query(
    value: EnvironmentHealthAttribute, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))
