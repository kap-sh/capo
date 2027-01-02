"""Generated from Smithy shape ``com.amazonaws.context#UpdateCurationPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.auto_reject_after_seconds
    import capo_context.types.client_token
    import capo_context.types.curation_policy_id
    import capo_context.types.curation_policy_revision
    import capo_context.types.policy_text
    import capo_context.types.resource_name
    import capo_context.types.user_defined_string


class UpdateCurationPolicyRequest(TypedDict, closed=True):
    client_token: NotRequired["capo_context.types.client_token.ClientToken"]
    """<p>Makes a retry safe: the same token with the same parameters returns the current policy instead of a ConflictException. A token used with different parameters is a ValidationException whose message names <code>clientToken</code>, checked first. A retry with the same parameters after the policy was deleted is a ConflictException.</p>"""
    curation_policy_id: "capo_context.types.curation_policy_id.CurationPolicyId"
    """<p>The ID of the curation policy to update.</p>"""
    revision_id: "capo_context.types.curation_policy_revision.CurationPolicyRevision"
    """<p>The <code>revisionId</code> of the working copy that you edited, as you last read it. If a concurrent edit advanced the revision, the request fails with <code>ConflictException</code>.</p>"""
    name: NotRequired["capo_context.types.resource_name.ResourceName"]
    """<p>The new name. If you omit it, the name is unchanged. This operation updates only the members that you include. You can't use it to clear an optional member.</p>"""
    description: NotRequired["capo_context.types.user_defined_string.UserDefinedString"]
    """<p>The new description. If you omit it, the description is unchanged.</p>"""
    policy_document: NotRequired["capo_context.types.policy_text.PolicyText"]
    """<p>The new Cedar policy document. If you omit it, the document is unchanged.</p>"""
    auto_reject_after_seconds: NotRequired[
        "capo_context.types.auto_reject_after_seconds.AutoRejectAfterSeconds"
    ]
    """<p>The new auto-reject window, in seconds, from 86,400 (1 day) to 15,552,000 (180 days). If you omit it, the window is unchanged. You can't clear it with this operation.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateCurationPolicyRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    out["curationPolicyId"] = value["curation_policy_id"]
    out["revisionId"] = value["revision_id"]
    if "name" in value:
        out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "policy_document" in value:
        out["policyDocument"] = value["policy_document"]
    if "auto_reject_after_seconds" in value:
        out["autoRejectAfterSeconds"] = value["auto_reject_after_seconds"]
    return out
