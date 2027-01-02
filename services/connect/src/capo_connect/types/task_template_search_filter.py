"""Generated from Smithy shape ``com.amazonaws.connect#TaskTemplateSearchFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.control_plane_attribute_filter
    import capo_connect.types.task_template_attribute_filter


class TaskTemplateSearchFilter(TypedDict, closed=True):
    attribute_filter: NotRequired[
        "capo_connect.types.control_plane_attribute_filter.ControlPlaneAttributeFilter"
    ]
    task_template_attribute_filter: NotRequired[
        "capo_connect.types.task_template_attribute_filter.TaskTemplateAttributeFilter"
    ]
    """<p>An object that can be used to specify Tag conditions inside the <code>SearchFilter</code>.</p> <p>This accepts an <code>OR</code> of <code>AND</code> input, expressed as a list of lists, where:</p> <ul> <li> <p>The top level list specifies conditions that need to be applied with <code>OR</code> operator.</p> </li> <li> <p>The inner list specifies conditions that need to be applied with <code>AND</code> operator.</p> </li> </ul> <note> <p>Only one of <code>AttributeFilter</code> or <code>TaskTemplateAttributeFilter</code> can be specified in the <code>SearchFilter</code>. A combination of both is not supported.</p> </note>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TaskTemplateSearchFilter) -> dict:
    out: dict = {}
    if "attribute_filter" in value:
        import capo_connect.types.control_plane_attribute_filter

        out["AttributeFilter"] = (
            capo_connect.types.control_plane_attribute_filter._serialize_json(
                value["attribute_filter"]
            )
        )
    if "task_template_attribute_filter" in value:
        import capo_connect.types.task_template_attribute_filter

        out["TaskTemplateAttributeFilter"] = (
            capo_connect.types.task_template_attribute_filter._serialize_json(
                value["task_template_attribute_filter"]
            )
        )
    return out
