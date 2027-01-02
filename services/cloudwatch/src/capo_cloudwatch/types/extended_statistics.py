"""Generated from Smithy shape ``com.amazonaws.cloudwatch#ExtendedStatistics``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch.types.extended_statistic

ExtendedStatistics: TypeAlias = list[
    "capo_cloudwatch.types.extended_statistic.ExtendedStatistic"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ExtendedStatistics) -> list:
    return list(value)


# --- awsQuery ser/de ---
def _serialize_query(
    value: ExtendedStatistics, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def _serialize_query_flat(
    value: ExtendedStatistics, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ExtendedStatistics) -> list:
    return list(value)
