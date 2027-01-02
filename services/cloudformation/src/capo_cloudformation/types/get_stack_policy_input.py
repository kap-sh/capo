"""Generated from Smithy shape ``com.amazonaws.cloudformation#GetStackPolicyInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudformation.types.stack_name


class GetStackPolicyInput(TypedDict, closed=True):
    stack_name: NotRequired["capo_cloudformation.types.stack_name.StackName"]
    """<p>The name or unique stack ID that's associated with the stack whose policy you want to get.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: GetStackPolicyInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "stack_name" in value:
        pairs.append((f"{key_prefix}StackName", str(value["stack_name"])))
