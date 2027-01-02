"""Generated from Smithy shape ``com.amazonaws.neptune#ServerlessV2ScalingConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptune.types.double_optional


class ServerlessV2ScalingConfiguration(TypedDict, closed=True):
    min_capacity: NotRequired["capo_neptune.types.double_optional.DoubleOptional"]
    """<p>The minimum number of Neptune capacity units (NCUs) for a DB instance in a Neptune Serverless cluster. You can specify NCU values in half-step increments, such as 8, 8.5, 9, and so on.</p>"""
    max_capacity: NotRequired["capo_neptune.types.double_optional.DoubleOptional"]
    """<p>The maximum number of Neptune capacity units (NCUs) for a DB instance in a Neptune Serverless cluster. You can specify NCU values in half-step increments, such as 40, 40.5, 41, and so on.</p>"""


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
