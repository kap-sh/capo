"""Generated from Smithy shape ``com.amazonaws.cloudformation#UpdateGeneratedTemplateInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudformation.types.generated_template_name
    import capo_cloudformation.types.jazz_logical_resource_ids
    import capo_cloudformation.types.refresh_all_resources
    import capo_cloudformation.types.resource_definitions
    import capo_cloudformation.types.template_configuration


class UpdateGeneratedTemplateInput(TypedDict, closed=True):
    generated_template_name: NotRequired[
        "capo_cloudformation.types.generated_template_name.GeneratedTemplateName"
    ]
    """<p>The name or Amazon Resource Name (ARN) of a generated template.</p>"""
    new_generated_template_name: NotRequired[
        "capo_cloudformation.types.generated_template_name.GeneratedTemplateName"
    ]
    """<p>An optional new name to assign to the generated template.</p>"""
    add_resources: NotRequired[
        "capo_cloudformation.types.resource_definitions.ResourceDefinitions"
    ]
    """<p>An optional list of resources to be added to the generated template.</p>"""
    remove_resources: NotRequired[
        "capo_cloudformation.types.jazz_logical_resource_ids.JazzLogicalResourceIds"
    ]
    """<p>A list of logical ids for resources to remove from the generated template.</p>"""
    refresh_all_resources: NotRequired[
        "capo_cloudformation.types.refresh_all_resources.RefreshAllResources"
    ]
    """<p>If <code>true</code>, update the resource properties in the generated template with their current live state. This feature is useful when the resource properties in your generated a template does not reflect the live state of the resource properties. This happens when a user update the resource properties after generating a template.</p>"""
    template_configuration: NotRequired[
        "capo_cloudformation.types.template_configuration.TemplateConfiguration"
    ]
    """<p>The configuration details of the generated template, including the <code>DeletionPolicy</code> and <code>UpdateReplacePolicy</code>.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: UpdateGeneratedTemplateInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "generated_template_name" in value:
        pairs.append(
            (
                f"{key_prefix}GeneratedTemplateName",
                str(value["generated_template_name"]),
            )
        )
    if "new_generated_template_name" in value:
        pairs.append(
            (
                f"{key_prefix}NewGeneratedTemplateName",
                str(value["new_generated_template_name"]),
            )
        )
    if "add_resources" in value:
        import capo_cloudformation.types.resource_definitions

        capo_cloudformation.types.resource_definitions._serialize_query(
            value["add_resources"], pairs, f"{key_prefix}AddResources"
        )
    if "remove_resources" in value:
        import capo_cloudformation.types.jazz_logical_resource_ids

        capo_cloudformation.types.jazz_logical_resource_ids._serialize_query(
            value["remove_resources"], pairs, f"{key_prefix}RemoveResources"
        )
    if "refresh_all_resources" in value:
        pairs.append(
            (
                f"{key_prefix}RefreshAllResources",
                "true" if value["refresh_all_resources"] else "false",
            )
        )
    if "template_configuration" in value:
        import capo_cloudformation.types.template_configuration

        capo_cloudformation.types.template_configuration._serialize_query(
            value["template_configuration"], pairs, f"{key_prefix}TemplateConfiguration"
        )
