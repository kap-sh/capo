"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#DescribeTargetHealthInputIncludeEnum``."""

from typing import Literal, TypeAlias

DescribeTargetHealthInputIncludeEnum: TypeAlias = Literal[
    "AnomalyDetection",
    "All",
]


# --- awsQuery ser/de ---
def _to_query_text(value: DescribeTargetHealthInputIncludeEnum) -> str:
    return value


def _serialize_query(
    value: DescribeTargetHealthInputIncludeEnum,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, _to_query_text(value)))
