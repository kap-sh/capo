"""Generated from Smithy shape ``com.amazonaws.docdb#ServerlessV2ScalingConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_docdb.types.double_optional


class ServerlessV2ScalingConfiguration(TypedDict, closed=True):
    min_capacity: NotRequired["capo_docdb.types.double_optional.DoubleOptional"]
    """<p>The minimum number of Amazon DocumentDB capacity units (DCUs) for an instance in an Amazon DocumentDB Serverless cluster. You can specify DCU values in half-step increments, such as 8, 8.5, 9, and so on.</p>"""
    max_capacity: NotRequired["capo_docdb.types.double_optional.DoubleOptional"]
    """<p>The maximum number of Amazon DocumentDB capacity units (DCUs) for an instance in an Amazon DocumentDB Serverless cluster. You can specify DCU values in half-step increments, such as 32, 32.5, 33, and so on.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ServerlessV2ScalingConfiguration, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "min_capacity" in value:
        pairs.append(
            (
                f"{key_prefix}MinCapacity",
                (
                    "NaN"
                    if value["min_capacity"] != value["min_capacity"]
                    else "Infinity"
                    if value["min_capacity"] == float("inf")
                    else "-Infinity"
                    if value["min_capacity"] == float("-inf")
                    else str(value["min_capacity"])
                ),
            )
        )
    if "max_capacity" in value:
        pairs.append(
            (
                f"{key_prefix}MaxCapacity",
                (
                    "NaN"
                    if value["max_capacity"] != value["max_capacity"]
                    else "Infinity"
                    if value["max_capacity"] == float("inf")
                    else "-Infinity"
                    if value["max_capacity"] == float("-inf")
                    else str(value["max_capacity"])
                ),
            )
        )
