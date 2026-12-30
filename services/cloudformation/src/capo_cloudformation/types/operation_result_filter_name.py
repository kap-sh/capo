"""Generated from Smithy shape ``com.amazonaws.cloudformation#OperationResultFilterName``."""

from typing import Literal, TypeAlias

OperationResultFilterName: TypeAlias = Literal["OPERATION_RESULT_STATUS",]


# --- awsQuery ser/de ---
def to_query_text(value: OperationResultFilterName) -> str:
    return value


def serialize_query(
    value: OperationResultFilterName, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))
