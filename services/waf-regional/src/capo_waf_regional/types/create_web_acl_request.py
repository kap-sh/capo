"""Generated from Smithy shape ``com.amazonaws.wafregional#CreateWebACLRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.change_token
    import capo_waf_regional.types.metric_name
    import capo_waf_regional.types.resource_name
    import capo_waf_regional.types.tag_list
    import capo_waf_regional.types.waf_action


class CreateWebACLRequest(TypedDict, closed=True):
    name: "capo_waf_regional.types.resource_name.ResourceName"
    """<p>A friendly name or description of the <a>WebACL</a>. You can't change <code>Name</code> after you create the <code>WebACL</code>.</p>"""
    metric_name: "capo_waf_regional.types.metric_name.MetricName"
    """<p>A friendly name or description for the metrics for this <code>WebACL</code>.The name can contain only alphanumeric characters (A-Z, a-z, 0-9), with maximum length 128 and minimum length one. It can't contain whitespace or metric names reserved for AWS WAF, including "All" and "Default_Action." You can't change <code>MetricName</code> after you create the <code>WebACL</code>.</p>"""
    default_action: "capo_waf_regional.types.waf_action.WafAction"
    """<p>The action that you want AWS WAF to take when a request doesn't match the criteria specified in any of the <code>Rule</code> objects that are associated with the <code>WebACL</code>.</p>"""
    change_token: "capo_waf_regional.types.change_token.ChangeToken"
    """<p>The value returned by the most recent call to <a>GetChangeToken</a>.</p>"""
    tags: NotRequired["capo_waf_regional.types.tag_list.TagList"]
    """<p></p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateWebACLRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    out["MetricName"] = value["metric_name"]
    import capo_waf_regional.types.waf_action

    out["DefaultAction"] = capo_waf_regional.types.waf_action._serialize_aws_json_1_1(
        value["default_action"]
    )
    out["ChangeToken"] = value["change_token"]
    if "tags" in value:
        import capo_waf_regional.types.tag_list

        out["Tags"] = capo_waf_regional.types.tag_list._serialize_aws_json_1_1(
            value["tags"]
        )
    return out
