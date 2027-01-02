"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#FlowTemplateFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.flow_template_filter_name
    import capo_iotthingsgraph.types.flow_template_filter_values


class FlowTemplateFilter(TypedDict, closed=True):
    name: "capo_iotthingsgraph.types.flow_template_filter_name.FlowTemplateFilterName"
    """<p>The name of the search filter field.</p>"""
    value: (
        "capo_iotthingsgraph.types.flow_template_filter_values.FlowTemplateFilterValues"
    )
    """<p>An array of string values for the search filter field. Multiple values function as AND criteria in the search.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FlowTemplateFilter) -> dict:
    out: dict = {}
    import capo_iotthingsgraph.types.flow_template_filter_name

    out["name"] = (
        capo_iotthingsgraph.types.flow_template_filter_name._serialize_aws_json_1_1(
            value["name"]
        )
    )
    import capo_iotthingsgraph.types.flow_template_filter_values

    out["value"] = (
        capo_iotthingsgraph.types.flow_template_filter_values._serialize_aws_json_1_1(
            value["value"]
        )
    )
    return out
