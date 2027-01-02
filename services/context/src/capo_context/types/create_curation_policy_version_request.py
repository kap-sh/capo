"""Generated from Smithy shape ``com.amazonaws.context#CreateCurationPolicyVersionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.client_token
    import capo_context.types.curation_policy_id
    import capo_context.types.curation_policy_revision


class CreateCurationPolicyVersionRequest(TypedDict, closed=True):
    client_token: NotRequired["capo_context.types.client_token.ClientToken"]
    """<p>A token that makes a retry safe. A retry with the same token and the same parameters returns the current policy instead of creating another version. A token used with different parameters is a ValidationException, checked first, and a retry with the same parameters after the policy was deleted is a ConflictException. Required at run time. The AWS SDKs generate one.</p>"""
    curation_policy_id: "capo_context.types.curation_policy_id.CurationPolicyId"
    """<p>The ID of the curation policy to publish a new version of.</p>"""
    revision_id: "capo_context.types.curation_policy_revision.CurationPolicyRevision"
    """<p>The <code>revisionId</code> of the working copy to publish, as last read. A working copy whose revision has since advanced is a ConflictException.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateCurationPolicyVersionRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    out["curationPolicyId"] = value["curation_policy_id"]
    out["revisionId"] = value["revision_id"]
    return out
