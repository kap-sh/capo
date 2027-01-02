"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#Filter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer_automation.types.automation_rule_filter_name
    import capo_compute_optimizer_automation.types.filter_values


class Filter(TypedDict, closed=True):
    name: "capo_compute_optimizer_automation.types.automation_rule_filter_name.AutomationRuleFilterName"
    """<p>The name of the filter field to apply.</p>"""
    values: "capo_compute_optimizer_automation.types.filter_values.FilterValues"
    """<p>The list of values to filter by for the specified filter field.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Filter) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    import capo_compute_optimizer_automation.types.filter_values

    out["values"] = (
        capo_compute_optimizer_automation.types.filter_values._serialize_aws_json_1_0(
            value["values"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Filter) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    import capo_compute_optimizer_automation.types.filter_values

    out["values"] = (
        capo_compute_optimizer_automation.types.filter_values._serialize_cbor(
            value["values"]
        )
    )
    return out
