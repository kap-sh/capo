"""Generated from Smithy shape ``com.amazonaws.context#CreateCurationPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.auto_reject_after_seconds
    import capo_context.types.client_token
    import capo_context.types.policy_text
    import capo_context.types.resource_name
    import capo_context.types.tag_map
    import capo_context.types.user_defined_string


class CreateCurationPolicyRequest(TypedDict, closed=True):
    client_token: NotRequired["capo_context.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to make the request idempotent. A retry with the same token and the same parameters returns the curation policy that the first request created. If you don't specify one, the AWS SDKs generate one.</p>"""
    name: "capo_context.types.resource_name.ResourceName"
    """<p>The name of the curation policy. 3 to 63 characters: it must start with a letter and can contain only ASCII letters, digits, and hyphens.</p>"""
    description: NotRequired["capo_context.types.user_defined_string.UserDefinedString"]
    """<p>A description of the curation policy. Up to 1,024 characters, with no control characters.</p>"""
    policy_document: "capo_context.types.policy_text.PolicyText"
    """<p>The policy's rules, as a Cedar policy document.</p>"""
    auto_reject_after_seconds: NotRequired[
        "capo_context.types.auto_reject_after_seconds.AutoRejectAfterSeconds"
    ]
    """<p>The number of seconds that a curation proposal held for review under this policy can wait for a decision before it is rejected automatically. Valid range: 86,400 (1 day) to 15,552,000 (180 days). If you omit it, proposals held under this policy are never rejected automatically.</p>"""
    tags: NotRequired["capo_context.types.tag_map.TagMap"]
    """<p>Tags to add to the curation policy when you create it: up to 200 in the request, of which at most 50 can be user tags. Keys can't start with <code>aws:</code>. To add tags, you also need <code>context:TagResource</code> permission on the new curation policy. If you specify more than 50 user tags, the request fails with <code>ServiceQuotaExceededException</code>, as on TagResource. If an AWS Organizations tag policy refuses a tag, the request fails with <code>ValidationException</code>.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateCurationPolicyRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    out["policyDocument"] = value["policy_document"]
    if "auto_reject_after_seconds" in value:
        out["autoRejectAfterSeconds"] = value["auto_reject_after_seconds"]
    if "tags" in value:
        import capo_context.types.tag_map

        out["tags"] = capo_context.types.tag_map.serialize_cbor(value["tags"])
    return out


def deserialize_cbor(data: dict) -> CreateCurationPolicyRequest:
    out: CreateCurationPolicyRequest = {}  # type: ignore[typeddict-item]
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("policyDocument") is not None:
        out["policy_document"] = data["policyDocument"]
    else:
        out["policy_document"] = ""
    if data.get("autoRejectAfterSeconds") is not None:
        out["auto_reject_after_seconds"] = data["autoRejectAfterSeconds"]
    if data.get("tags") is not None:
        import capo_context.types.tag_map

        out["tags"] = capo_context.types.tag_map.deserialize_cbor(data["tags"])
    return out
