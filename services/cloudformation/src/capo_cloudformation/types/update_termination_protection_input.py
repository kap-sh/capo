"""Generated from Smithy shape ``com.amazonaws.cloudformation#UpdateTerminationProtectionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudformation.types.enable_termination_protection
    import capo_cloudformation.types.stack_name_or_id


class UpdateTerminationProtectionInput(TypedDict, closed=True):
    enable_termination_protection: NotRequired[
        "capo_cloudformation.types.enable_termination_protection.EnableTerminationProtection"
    ]
    """<p>Whether to enable termination protection on the specified stack.</p>"""
    stack_name: NotRequired["capo_cloudformation.types.stack_name_or_id.StackNameOrId"]
    """<p>The name or unique ID of the stack for which you want to set termination protection.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: UpdateTerminationProtectionInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "enable_termination_protection" in value:
        pairs.append(
            (
                f"{key_prefix}EnableTerminationProtection",
                "true" if value["enable_termination_protection"] else "false",
            )
        )
    if "stack_name" in value:
        pairs.append((f"{key_prefix}StackName", str(value["stack_name"])))
