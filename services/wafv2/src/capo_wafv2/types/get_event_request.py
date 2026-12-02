"""Generated from Smithy shape ``com.amazonaws.wafv2#GetEventRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.entity_id
    import capo_wafv2.types.resource_arn
    import capo_wafv2.types.scope


class GetEventRequest(TypedDict, closed=True):
    scope: "capo_wafv2.types.scope.Scope"
    """<p>Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use <code>CLOUDFRONT</code>.</p> <p>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows: </p> <ul> <li> <p>CLI - Specify the Region when you use the CloudFront scope: <code>--scope=CLOUDFRONT --region=us-east-1</code>. </p> </li> <li> <p>API and SDKs - For all calls, use the Region endpoint us-east-1. </p> </li> </ul>"""
    event_id: "capo_wafv2.types.entity_id.EntityId"
    """<p>The unique identifier of the event. WAF returns the event ID in the responses to <a>ListEvents</a> and <a>ListEventsByWebACL</a>.</p>"""
    web_acl_arn: "capo_wafv2.types.resource_arn.ResourceArn"
    """<p>The Amazon Resource Name (ARN) of the web ACL that the event is associated with.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetEventRequest) -> dict:
    out: dict = {}
    import capo_wafv2.types.scope

    out["Scope"] = capo_wafv2.types.scope.serialize_aws_json_1_1(value["scope"])
    out["EventId"] = value["event_id"]
    out["WebAclArn"] = value["web_acl_arn"]
    return out


def deserialize_aws_json_1_1(data: dict) -> GetEventRequest:
    out: GetEventRequest = {}  # type: ignore[typeddict-item]
    if data.get("Scope") is not None:
        import capo_wafv2.types.scope

        out["scope"] = capo_wafv2.types.scope.deserialize_aws_json_1_1(data["Scope"])
    else:
        import typing

        out["scope"] = typing.cast("capo_wafv2.types.scope.Scope", "")
    if data.get("EventId") is not None:
        out["event_id"] = data["EventId"]
    else:
        out["event_id"] = ""
    if data.get("WebAclArn") is not None:
        out["web_acl_arn"] = data["WebAclArn"]
    else:
        out["web_acl_arn"] = ""
    return out
