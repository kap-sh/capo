"""Generated from Smithy shape ``com.amazonaws.cloudformation#OperationResultFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudformation.types.operation_result_filter_name
    import capo_cloudformation.types.operation_result_filter_values


class OperationResultFilter(TypedDict, closed=True):
    name: NotRequired[
        "capo_cloudformation.types.operation_result_filter_name.OperationResultFilterName"
    ]
    """<p>The type of filter to apply.</p>"""
    values: NotRequired[
        "capo_cloudformation.types.operation_result_filter_values.OperationResultFilterValues"
    ]
    """<p>The value to filter by.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: OperationResultFilter, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "name" in value:
        import capo_cloudformation.types.operation_result_filter_name

        capo_cloudformation.types.operation_result_filter_name._serialize_query(
            value["name"], pairs, f"{key_prefix}Name"
        )
    if "values" in value:
        pairs.append((f"{key_prefix}Values", str(value["values"])))
