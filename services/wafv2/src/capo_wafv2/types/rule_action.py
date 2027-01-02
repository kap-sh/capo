"""Generated from Smithy shape ``com.amazonaws.wafv2#RuleAction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.allow_action
    import capo_wafv2.types.block_action
    import capo_wafv2.types.captcha_action
    import capo_wafv2.types.challenge_action
    import capo_wafv2.types.count_action
    import capo_wafv2.types.monetize_action


class RuleAction(TypedDict, closed=True):
    block: NotRequired["capo_wafv2.types.block_action.BlockAction"]
    """<p>Instructs WAF to block the web request.</p>"""
    allow: NotRequired["capo_wafv2.types.allow_action.AllowAction"]
    """<p>Instructs WAF to allow the web request.</p>"""
    count: NotRequired["capo_wafv2.types.count_action.CountAction"]
    """<p>Instructs WAF to count the web request and then continue evaluating the request using the remaining rules in the web ACL.</p>"""
    captcha: NotRequired["capo_wafv2.types.captcha_action.CaptchaAction"]
    """<p>Instructs WAF to run a <code>CAPTCHA</code> check against the web request.</p>"""
    challenge: NotRequired["capo_wafv2.types.challenge_action.ChallengeAction"]
    """<p>Instructs WAF to run a <code>Challenge</code> check against the web request.</p>"""
    monetize: NotRequired["capo_wafv2.types.monetize_action.MonetizeAction"]
    """<p>Instructs WAF to return an HTTP 402 Payment Required response with a price manifest. The requesting client can complete payment and resubmit the request to gain access. This is a terminating action-requests that do not complete payment are blocked. This action is available only for web ACLs associated with Amazon CloudFront distributions and requires a <code>MonetizationConfig</code> on the web ACL.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RuleAction) -> dict:
    out: dict = {}
    if "block" in value:
        import capo_wafv2.types.block_action

        out["Block"] = capo_wafv2.types.block_action._serialize_aws_json_1_1(
            value["block"]
        )
    if "allow" in value:
        import capo_wafv2.types.allow_action

        out["Allow"] = capo_wafv2.types.allow_action._serialize_aws_json_1_1(
            value["allow"]
        )
    if "count" in value:
        import capo_wafv2.types.count_action

        out["Count"] = capo_wafv2.types.count_action._serialize_aws_json_1_1(
            value["count"]
        )
    if "captcha" in value:
        import capo_wafv2.types.captcha_action

        out["Captcha"] = capo_wafv2.types.captcha_action._serialize_aws_json_1_1(
            value["captcha"]
        )
    if "challenge" in value:
        import capo_wafv2.types.challenge_action

        out["Challenge"] = capo_wafv2.types.challenge_action._serialize_aws_json_1_1(
            value["challenge"]
        )
    if "monetize" in value:
        import capo_wafv2.types.monetize_action

        out["Monetize"] = capo_wafv2.types.monetize_action._serialize_aws_json_1_1(
            value["monetize"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> RuleAction:
    out: RuleAction = {}  # type: ignore[typeddict-item]
    if data.get("Block") is not None:
        import capo_wafv2.types.block_action

        out["block"] = capo_wafv2.types.block_action._deserialize_aws_json_1_1(
            data["Block"]
        )
    if data.get("Allow") is not None:
        import capo_wafv2.types.allow_action

        out["allow"] = capo_wafv2.types.allow_action._deserialize_aws_json_1_1(
            data["Allow"]
        )
    if data.get("Count") is not None:
        import capo_wafv2.types.count_action

        out["count"] = capo_wafv2.types.count_action._deserialize_aws_json_1_1(
            data["Count"]
        )
    if data.get("Captcha") is not None:
        import capo_wafv2.types.captcha_action

        out["captcha"] = capo_wafv2.types.captcha_action._deserialize_aws_json_1_1(
            data["Captcha"]
        )
    if data.get("Challenge") is not None:
        import capo_wafv2.types.challenge_action

        out["challenge"] = capo_wafv2.types.challenge_action._deserialize_aws_json_1_1(
            data["Challenge"]
        )
    if data.get("Monetize") is not None:
        import capo_wafv2.types.monetize_action

        out["monetize"] = capo_wafv2.types.monetize_action._deserialize_aws_json_1_1(
            data["Monetize"]
        )
    return out
