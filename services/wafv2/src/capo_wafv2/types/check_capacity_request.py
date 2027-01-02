"""Generated from Smithy shape ``com.amazonaws.wafv2#CheckCapacityRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.rules
    import capo_wafv2.types.scope


class CheckCapacityRequest(TypedDict, closed=True):
    scope: "capo_wafv2.types.scope.Scope"
    """<p>Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use <code>CLOUDFRONT</code>.</p> <p>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows: </p> <ul> <li> <p>CLI - Specify the Region when you use the CloudFront scope: <code>--scope=CLOUDFRONT --region=us-east-1</code>. </p> </li> <li> <p>API and SDKs - For all calls, use the Region endpoint us-east-1. </p> </li> </ul>"""
    rules: "capo_wafv2.types.rules.Rules"
    """<p>An array of <a>Rule</a> that you're configuring to use in a rule group or web ACL. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CheckCapacityRequest) -> dict:
    out: dict = {}
    import capo_wafv2.types.scope

    out["Scope"] = capo_wafv2.types.scope._serialize_aws_json_1_1(value["scope"])
    import capo_wafv2.types.rules

    out["Rules"] = capo_wafv2.types.rules._serialize_aws_json_1_1(value["rules"])
    return out
