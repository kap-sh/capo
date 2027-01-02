"""Generated from Smithy shape ``com.amazonaws.cloudwatch#Values``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch.types.datapoint_value

Values: TypeAlias = list["capo_cloudwatch.types.datapoint_value.DatapointValue"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Values) -> list:
    return [
        (
            "NaN"
            if item != item
            else "Infinity"
            if item == float("inf")
            else "-Infinity"
            if item == float("-inf")
            else item
        )
        for item in value
    ]


# --- awsQuery ser/de ---
def _serialize_query(value: Values, pairs: list[tuple[str, str]], prefix: str) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append(
            (
                f"{prefix}.member.{n}",
                (
                    "NaN"
                    if item != item
                    else "Infinity"
                    if item == float("inf")
                    else "-Infinity"
                    if item == float("-inf")
                    else str(item)
                ),
            )
        )


def _serialize_query_flat(
    value: Values, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append(
            (
                f"{prefix}.{n}",
                (
                    "NaN"
                    if item != item
                    else "Infinity"
                    if item == float("inf")
                    else "-Infinity"
                    if item == float("-inf")
                    else str(item)
                ),
            )
        )


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Values) -> list:
    return list(value)
