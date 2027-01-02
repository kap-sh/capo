"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsTagFilterCondition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_tag_filter_value_list
    import capo_connect.types.string


class AnalyticsTagFilterCondition(TypedDict, closed=True):
    resource_type: "capo_connect.types.string.String"
    """<p>The resource type that the tags belong to.</p> <p>Valid resource types: <code>AGENT</code> | <code>CONTACT_CATEGORY</code> | <code>EVALUATION_FORM</code> | <code>EVALUATOR_ID</code> | <code>FLOWS_RESOURCE_ID</code> | <code>FLOWS_MODULE_RESOURCE_ID</code> | <code>INITIATING_FLOW</code> | <code>QUEUE</code> | <code>ROUTING_PROFILE</code> | <code>TEST_CASE</code> | </p>"""
    values: NotRequired[
        "capo_connect.types.analytics_tag_filter_value_list.AnalyticsTagFilterValueList"
    ]
    """<p>The tags to match.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsTagFilterCondition) -> dict:
    out: dict = {}
    out["ResourceType"] = value["resource_type"]
    if "values" in value:
        import capo_connect.types.analytics_tag_filter_value_list

        out["Values"] = (
            capo_connect.types.analytics_tag_filter_value_list._serialize_json(
                value["values"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AnalyticsTagFilterCondition:
    out: AnalyticsTagFilterCondition = {}  # type: ignore[typeddict-item]
    if data.get("ResourceType") is not None:
        out["resource_type"] = data["ResourceType"]
    else:
        out["resource_type"] = ""
    if data.get("Values") is not None:
        import capo_connect.types.analytics_tag_filter_value_list

        out["values"] = (
            capo_connect.types.analytics_tag_filter_value_list._deserialize_json(
                data["Values"]
            )
        )
    return out
