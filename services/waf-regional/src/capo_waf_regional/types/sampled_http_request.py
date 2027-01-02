"""Generated from Smithy shape ``com.amazonaws.wafregional#SampledHTTPRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_waf_regional.errors import DeserializationError

if TYPE_CHECKING:
    import capo_waf_regional.types.action
    import capo_waf_regional.types.http_request
    import capo_waf_regional.types.resource_id
    import capo_waf_regional.types.sample_weight
    import capo_waf_regional.types.timestamp


class SampledHTTPRequest(TypedDict, closed=True):
    request: "capo_waf_regional.types.http_request.HTTPRequest"
    """<p>A complex type that contains detailed information about the request.</p>"""
    weight: "capo_waf_regional.types.sample_weight.SampleWeight"
    """<p>A value that indicates how one result in the response relates proportionally to other results in the response. A result that has a weight of <code>2</code> represents roughly twice as many CloudFront web requests as a result that has a weight of <code>1</code>.</p>"""
    timestamp: NotRequired["capo_waf_regional.types.timestamp.Timestamp"]
    """<p>The time at which AWS WAF received the request from your AWS resource, in Unix time format (in seconds).</p>"""
    action: NotRequired["capo_waf_regional.types.action.Action"]
    """<p>The action for the <code>Rule</code> that the request matched: <code>ALLOW</code>, <code>BLOCK</code>, or <code>COUNT</code>.</p>"""
    rule_within_rule_group: NotRequired[
        "capo_waf_regional.types.resource_id.ResourceId"
    ]
    """<p>This value is returned if the <code>GetSampledRequests</code> request specifies the ID of a <code>RuleGroup</code> rather than the ID of an individual rule. <code>RuleWithinRuleGroup</code> is the rule within the specified <code>RuleGroup</code> that matched the request listed in the response.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SampledHTTPRequest:
    out: SampledHTTPRequest = {}  # type: ignore[typeddict-item]
    if data.get("Request") is not None:
        import capo_waf_regional.types.http_request

        out["request"] = capo_waf_regional.types.http_request._deserialize_aws_json_1_1(
            data["Request"]
        )
    else:
        raise DeserializationError("SampledHTTPRequest.request required")
    if data.get("Weight") is not None:
        out["weight"] = data["Weight"]
    else:
        out["weight"] = 0
    if data.get("Timestamp") is not None:
        import capo_waf_regional.types.timestamp

        out["timestamp"] = capo_waf_regional.types.timestamp._deserialize_aws_json_1_1(
            data["Timestamp"]
        )
    if data.get("Action") is not None:
        out["action"] = data["Action"]
    if data.get("RuleWithinRuleGroup") is not None:
        out["rule_within_rule_group"] = data["RuleWithinRuleGroup"]
    return out
