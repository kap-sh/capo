"""Generated from Smithy shape ``com.amazonaws.lambda#StopDurableExecutionsByFunctionStatusFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lambda.types.stop_durable_executions_by_function_status_filter

StopDurableExecutionsByFunctionStatusFilterList: TypeAlias = list[
    "capo_lambda.types.stop_durable_executions_by_function_status_filter.StopDurableExecutionsByFunctionStatusFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: StopDurableExecutionsByFunctionStatusFilterList) -> list:
    import capo_lambda.types.stop_durable_executions_by_function_status_filter

    out: list = []
    for item in value:
        out.append(
            capo_lambda.types.stop_durable_executions_by_function_status_filter._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> StopDurableExecutionsByFunctionStatusFilterList:
    import capo_lambda.types.stop_durable_executions_by_function_status_filter

    out: StopDurableExecutionsByFunctionStatusFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lambda.types.stop_durable_executions_by_function_status_filter._deserialize_json(
                item
            )
        )
    return out
