"""Generated from Smithy shape ``com.amazonaws.cloudformation#OperationResultFilterName``."""

from typing import Literal, TypeAlias

OperationResultFilterName: TypeAlias = Literal["OPERATION_RESULT_STATUS",]


# --- awsQuery ser/de ---
def _to_query_text(value: OperationResultFilterName) -> str:
    return value


def _serialize_query(
    value: OperationResultFilterName, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
