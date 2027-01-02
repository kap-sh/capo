"""Generated from Smithy shape ``com.amazonaws.cloudformation#GetGeneratedTemplateInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudformation.types.generated_template_name
    import capo_cloudformation.types.template_format


class GetGeneratedTemplateInput(TypedDict, closed=True):
    format: NotRequired["capo_cloudformation.types.template_format.TemplateFormat"]
    """<p>The language to use to retrieve for the generated template. Supported values are:</p> <ul> <li> <p> <code>JSON</code> </p> </li> <li> <p> <code>YAML</code> </p> </li> </ul>"""
    generated_template_name: NotRequired[
        "capo_cloudformation.types.generated_template_name.GeneratedTemplateName"
    ]
    """<p>The name or Amazon Resource Name (ARN) of the generated template. The format is <code>arn:${Partition}:cloudformation:${Region}:${Account}:generatedtemplate/${Id}</code>. For example, <code>arn:aws:cloudformation:<i>us-east-1</i>:<i>123456789012</i>:generatedtemplate/<i>2e8465c1-9a80-43ea-a3a3-4f2d692fe6dc</i> </code>.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: GetGeneratedTemplateInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "format" in value:
        import capo_cloudformation.types.template_format

        capo_cloudformation.types.template_format._serialize_query(
            value["format"], pairs, f"{key_prefix}Format"
        )
    if "generated_template_name" in value:
        pairs.append(
            (
                f"{key_prefix}GeneratedTemplateName",
                str(value["generated_template_name"]),
            )
        )
