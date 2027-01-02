"""Generated from Smithy shape ``com.amazonaws.wafv2#SampledHTTPRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_wafv2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_wafv2.types.action
    import capo_wafv2.types.captcha_response
    import capo_wafv2.types.challenge_response
    import capo_wafv2.types.entity_name
    import capo_wafv2.types.http_headers
    import capo_wafv2.types.http_request
    import capo_wafv2.types.labels
    import capo_wafv2.types.response_status_code
    import capo_wafv2.types.sample_weight
    import capo_wafv2.types.timestamp


class SampledHTTPRequest(TypedDict, closed=True):
    request: "capo_wafv2.types.http_request.HTTPRequest"
    """<p>A complex type that contains detailed information about the request.</p>"""
    weight: "capo_wafv2.types.sample_weight.SampleWeight"
    """<p>A value that indicates how one result in the response relates proportionally to other results in the response. For example, a result that has a weight of <code>2</code> represents roughly twice as many web requests as a result that has a weight of <code>1</code>.</p>"""
    timestamp: NotRequired["capo_wafv2.types.timestamp.Timestamp"]
    """<p>The time at which WAF received the request from your Amazon Web Services resource, in Unix time format (in seconds).</p>"""
    action: NotRequired["capo_wafv2.types.action.Action"]
    """<p>The action that WAF applied to the request.</p>"""
    rule_name_within_rule_group: NotRequired["capo_wafv2.types.entity_name.EntityName"]
    """<p>The name of the <code>Rule</code> that the request matched. For managed rule groups, the format for this name is <code><vendor name>#<managed rule group name>#<rule name></code>. For your own rule groups, the format for this name is <code><rule group name>#<rule name></code>. If the rule is not in a rule group, this field is absent. </p>"""
    request_headers_inserted: NotRequired["capo_wafv2.types.http_headers.HTTPHeaders"]
    """<p>Custom request headers inserted by WAF into the request, according to the custom request configuration for the matching rule action.</p>"""
    response_code_sent: NotRequired[
        "capo_wafv2.types.response_status_code.ResponseStatusCode"
    ]
    """<p>The response code that was sent for the request.</p>"""
    labels: NotRequired["capo_wafv2.types.labels.Labels"]
    """<p>Labels applied to the web request by matching rules. WAF applies fully qualified labels to matching web requests. A fully qualified label is the concatenation of a label namespace and a rule label. The rule's rule group or web ACL defines the label namespace. </p> <p>For example, <code>awswaf:111122223333:myRuleGroup:testRules:testNS1:testNS2:labelNameA</code> or <code>awswaf:managed:aws:managed-rule-set:header:encoding:utf8</code>. </p>"""
    captcha_response: NotRequired["capo_wafv2.types.captcha_response.CaptchaResponse"]
    """<p>The <code>CAPTCHA</code> response for the request.</p>"""
    challenge_response: NotRequired[
        "capo_wafv2.types.challenge_response.ChallengeResponse"
    ]
    """<p>The <code>Challenge</code> response for the request.</p>"""
    overridden_action: NotRequired["capo_wafv2.types.action.Action"]
    """<p>Used only for rule group rules that have a rule action override in place in the web ACL. This is the action that the rule group rule is configured for, and not the action that was applied to the request. The action that WAF applied is the <code>Action</code> value. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SampledHTTPRequest:
    out: SampledHTTPRequest = {}  # type: ignore[typeddict-item]
    if data.get("Request") is not None:
        import capo_wafv2.types.http_request

        out["request"] = capo_wafv2.types.http_request._deserialize_aws_json_1_1(
            data["Request"]
        )
    else:
        raise DeserializationError("SampledHTTPRequest.request required")
    if data.get("Weight") is not None:
        out["weight"] = data["Weight"]
    else:
        out["weight"] = 0
    if data.get("Timestamp") is not None:
        import capo_wafv2.types.timestamp

        out["timestamp"] = capo_wafv2.types.timestamp._deserialize_aws_json_1_1(
            data["Timestamp"]
        )
    if data.get("Action") is not None:
        out["action"] = data["Action"]
    if data.get("RuleNameWithinRuleGroup") is not None:
        out["rule_name_within_rule_group"] = data["RuleNameWithinRuleGroup"]
    if data.get("RequestHeadersInserted") is not None:
        import capo_wafv2.types.http_headers

        out["request_headers_inserted"] = (
            capo_wafv2.types.http_headers._deserialize_aws_json_1_1(
                data["RequestHeadersInserted"]
            )
        )
    if data.get("ResponseCodeSent") is not None:
        out["response_code_sent"] = data["ResponseCodeSent"]
    if data.get("Labels") is not None:
        import capo_wafv2.types.labels

        out["labels"] = capo_wafv2.types.labels._deserialize_aws_json_1_1(
            data["Labels"]
        )
    if data.get("CaptchaResponse") is not None:
        import capo_wafv2.types.captcha_response

        out["captcha_response"] = (
            capo_wafv2.types.captcha_response._deserialize_aws_json_1_1(
                data["CaptchaResponse"]
            )
        )
    if data.get("ChallengeResponse") is not None:
        import capo_wafv2.types.challenge_response

        out["challenge_response"] = (
            capo_wafv2.types.challenge_response._deserialize_aws_json_1_1(
                data["ChallengeResponse"]
            )
        )
    if data.get("OverriddenAction") is not None:
        out["overridden_action"] = data["OverriddenAction"]
    return out
