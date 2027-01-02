"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#ListOfDescribeTargetHealthIncludeOptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.describe_target_health_input_include_enum

ListOfDescribeTargetHealthIncludeOptions: TypeAlias = list[
    "capo_elastic_load_balancing_v2.types.describe_target_health_input_include_enum.DescribeTargetHealthInputIncludeEnum"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: ListOfDescribeTargetHealthIncludeOptions,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    import capo_elastic_load_balancing_v2.types.describe_target_health_input_include_enum

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_load_balancing_v2.types.describe_target_health_input_include_enum._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: ListOfDescribeTargetHealthIncludeOptions,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    import capo_elastic_load_balancing_v2.types.describe_target_health_input_include_enum

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_load_balancing_v2.types.describe_target_health_input_include_enum._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
