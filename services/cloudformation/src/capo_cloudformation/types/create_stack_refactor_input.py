"""Generated from Smithy shape ``com.amazonaws.cloudformation#CreateStackRefactorInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudformation.types.description
    import capo_cloudformation.types.enable_stack_creation
    import capo_cloudformation.types.resource_mappings
    import capo_cloudformation.types.stack_definitions


class CreateStackRefactorInput(TypedDict, closed=True):
    description: NotRequired["capo_cloudformation.types.description.Description"]
    """<p>A description to help you identify the stack refactor.</p>"""
    enable_stack_creation: NotRequired[
        "capo_cloudformation.types.enable_stack_creation.EnableStackCreation"
    ]
    """<p>Determines if a new stack is created with the refactor.</p>"""
    resource_mappings: NotRequired[
        "capo_cloudformation.types.resource_mappings.ResourceMappings"
    ]
    """<p>The mappings for the stack resource <code>Source</code> and stack resource <code>Destination</code>.</p>"""
    stack_definitions: NotRequired[
        "capo_cloudformation.types.stack_definitions.StackDefinitions"
    ]
    """<p>The stacks being refactored.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CreateStackRefactorInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "description" in value:
        pairs.append((f"{key_prefix}Description", str(value["description"])))
    if "enable_stack_creation" in value:
        pairs.append(
            (
                f"{key_prefix}EnableStackCreation",
                "true" if value["enable_stack_creation"] else "false",
            )
        )
    if "resource_mappings" in value:
        import capo_cloudformation.types.resource_mappings

        capo_cloudformation.types.resource_mappings._serialize_query(
            value["resource_mappings"], pairs, f"{key_prefix}ResourceMappings"
        )
    if "stack_definitions" in value:
        import capo_cloudformation.types.stack_definitions

        capo_cloudformation.types.stack_definitions._serialize_query(
            value["stack_definitions"], pairs, f"{key_prefix}StackDefinitions"
        )
