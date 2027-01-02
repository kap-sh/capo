"""Generated from Smithy shape ``com.amazonaws.costexplorer#RootCause``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.generic_string
    import capo_cost_explorer.types.root_cause_impact


class RootCause(TypedDict, closed=True):
    service: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The Amazon Web Services service name that's associated with the cost anomaly. </p>"""
    region: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The Amazon Web Services Region that's associated with the cost anomaly. </p>"""
    linked_account: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The member account value that's associated with the cost anomaly. </p>"""
    linked_account_name: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The member account name value that's associated with the cost anomaly.</p>"""
    usage_type: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The <code>UsageType</code> value that's associated with the cost anomaly. </p>"""
    impact: NotRequired["capo_cost_explorer.types.root_cause_impact.RootCauseImpact"]
    """<p>The dollar impact for the root cause.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RootCause:
    out: RootCause = {}  # type: ignore[typeddict-item]
    if data.get("Service") is not None:
        out["service"] = data["Service"]
    if data.get("Region") is not None:
        out["region"] = data["Region"]
    if data.get("LinkedAccount") is not None:
        out["linked_account"] = data["LinkedAccount"]
    if data.get("LinkedAccountName") is not None:
        out["linked_account_name"] = data["LinkedAccountName"]
    if data.get("UsageType") is not None:
        out["usage_type"] = data["UsageType"]
    if data.get("Impact") is not None:
        import capo_cost_explorer.types.root_cause_impact

        out["impact"] = (
            capo_cost_explorer.types.root_cause_impact._deserialize_aws_json_1_1(
                data["Impact"]
            )
        )
    return out
