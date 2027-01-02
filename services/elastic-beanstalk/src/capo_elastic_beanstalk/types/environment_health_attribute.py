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
def _to_query_text(value: EnvironmentHealthAttribute) -> str:
    return value


def _serialize_query(
    value: EnvironmentHealthAttribute, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
