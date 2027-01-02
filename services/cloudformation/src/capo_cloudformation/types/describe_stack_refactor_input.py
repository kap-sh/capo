"""Generated from Smithy shape ``com.amazonaws.cloudformation#DescribeStackRefactorInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudformation.types.stack_refactor_id


class DescribeStackRefactorInput(TypedDict, closed=True):
    stack_refactor_id: NotRequired[
        "capo_cloudformation.types.stack_refactor_id.StackRefactorId"
    ]
    """<p>The ID associated with the stack refactor created from the <a>CreateStackRefactor</a> action.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeStackRefactorInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "stack_refactor_id" in value:
        pairs.append((f"{key_prefix}StackRefactorId", str(value["stack_refactor_id"])))
