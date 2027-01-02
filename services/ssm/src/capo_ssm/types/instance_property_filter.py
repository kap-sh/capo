"""Generated from Smithy shape ``com.amazonaws.ssm#InstancePropertyFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.instance_property_filter_key
    import capo_ssm.types.instance_property_filter_value_set


class InstancePropertyFilter(TypedDict, closed=True):
    key: "capo_ssm.types.instance_property_filter_key.InstancePropertyFilterKey"
    """<p>The name of the filter.</p>"""
    value_set: "capo_ssm.types.instance_property_filter_value_set.InstancePropertyFilterValueSet"
    """<p>The filter values.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InstancePropertyFilter) -> dict:
    out: dict = {}
    import capo_ssm.types.instance_property_filter_key

    out["key"] = capo_ssm.types.instance_property_filter_key._serialize_aws_json_1_1(
        value["key"]
    )
    import capo_ssm.types.instance_property_filter_value_set

    out["valueSet"] = (
        capo_ssm.types.instance_property_filter_value_set._serialize_aws_json_1_1(
            value["value_set"]
        )
    )
    return out
