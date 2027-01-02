"""Generated from Smithy shape ``com.amazonaws.cloudformation#Output``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.description
    import capo_cloudformation.types.export_name
    import capo_cloudformation.types.output_key
    import capo_cloudformation.types.output_value


class Output(TypedDict, closed=True):
    output_key: NotRequired["capo_cloudformation.types.output_key.OutputKey"]
    """<p>The key associated with the output.</p>"""
    output_value: NotRequired["capo_cloudformation.types.output_value.OutputValue"]
    """<p>The value associated with the output.</p>"""
    description: NotRequired["capo_cloudformation.types.description.Description"]
    """<p>User defined description associated with the output.</p>"""
    export_name: NotRequired["capo_cloudformation.types.export_name.ExportName"]
    """<p>The name of the export associated with the output.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> Output:
    out: Output = {}  # type: ignore[typeddict-item]
    child_output_key = el.find("OutputKey")
    if child_output_key is not None:
        out["output_key"] = str(child_output_key.text or "")
    child_output_value = el.find("OutputValue")
    if child_output_value is not None:
        out["output_value"] = str(child_output_value.text or "")
    child_description = el.find("Description")
    if child_description is not None:
        out["description"] = str(child_description.text or "")
    child_export_name = el.find("ExportName")
    if child_export_name is not None:
        out["export_name"] = str(child_export_name.text or "")
    return out
