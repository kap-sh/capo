"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#BusinessPlanHistoryAttributeChange``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.business_plan_history_attribute_name
    import capo_partnercentral_account.types.business_plan_history_attribute_value


class BusinessPlanHistoryAttributeChange(TypedDict, closed=True):
    attribute_name: "capo_partnercentral_account.types.business_plan_history_attribute_name.BusinessPlanHistoryAttributeName"
    """<p>The name of the attribute that changed. Fields in an item's <code>Detail</code> start with <code>Detail.</code>, for example <code>Detail.Priority</code>.</p>"""
    old_value: NotRequired[
        "capo_partnercentral_account.types.business_plan_history_attribute_value.BusinessPlanHistoryAttributeValue"
    ]
    """<p>The value before the change. The response doesn't include this field if the entry records a creation, or if the attribute had no value.</p>"""
    new_value: NotRequired[
        "capo_partnercentral_account.types.business_plan_history_attribute_value.BusinessPlanHistoryAttributeValue"
    ]
    """<p>The value after the change. The response doesn't include this field if the change removed the value.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: BusinessPlanHistoryAttributeChange) -> dict:
    out: dict = {}
    out["AttributeName"] = value["attribute_name"]
    if "old_value" in value:
        out["OldValue"] = value["old_value"]
    if "new_value" in value:
        out["NewValue"] = value["new_value"]
    return out


def deserialize_aws_json_1_0(data: dict) -> BusinessPlanHistoryAttributeChange:
    out: BusinessPlanHistoryAttributeChange = {}  # type: ignore[typeddict-item]
    if data.get("AttributeName") is not None:
        out["attribute_name"] = data["AttributeName"]
    else:
        out["attribute_name"] = ""
    if data.get("OldValue") is not None:
        out["old_value"] = data["OldValue"]
    if data.get("NewValue") is not None:
        out["new_value"] = data["NewValue"]
    return out


def redact_sensitive(value: BusinessPlanHistoryAttributeChange) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "old_value" in value:
        out["old_value"] = "*** Sensitive Data Redacted ***"
    if "new_value" in value:
        out["new_value"] = "*** Sensitive Data Redacted ***"
    return out
