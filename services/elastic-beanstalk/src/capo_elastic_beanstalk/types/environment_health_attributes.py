"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#EnvironmentHealthAttributes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.environment_health_attribute

EnvironmentHealthAttributes: TypeAlias = list[
    "capo_elastic_beanstalk.types.environment_health_attribute.EnvironmentHealthAttribute"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: EnvironmentHealthAttributes, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elastic_beanstalk.types.environment_health_attribute

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_beanstalk.types.environment_health_attribute._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: EnvironmentHealthAttributes, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elastic_beanstalk.types.environment_health_attribute

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_beanstalk.types.environment_health_attribute._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
