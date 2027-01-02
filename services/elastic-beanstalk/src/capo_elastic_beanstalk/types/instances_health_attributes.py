"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#InstancesHealthAttributes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.instances_health_attribute

InstancesHealthAttributes: TypeAlias = list[
    "capo_elastic_beanstalk.types.instances_health_attribute.InstancesHealthAttribute"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: InstancesHealthAttributes, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elastic_beanstalk.types.instances_health_attribute

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_beanstalk.types.instances_health_attribute._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: InstancesHealthAttributes, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elastic_beanstalk.types.instances_health_attribute

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_beanstalk.types.instances_health_attribute._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
