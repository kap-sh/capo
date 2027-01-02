"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#DocumentAcl``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.document_acl_membership


class DocumentAcl(TypedDict, closed=True):
    allow_list: NotRequired[
        "capo_bedrock_agent_runtime.types.document_acl_membership.DocumentAclMembership"
    ]
    """<p>The list of principals allowed access to the document.</p>"""
    deny_list: NotRequired[
        "capo_bedrock_agent_runtime.types.document_acl_membership.DocumentAclMembership"
    ]
    """<p>The list of principals denied access to the document.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DocumentAcl:
    out: DocumentAcl = {}  # type: ignore[typeddict-item]
    if data.get("allowList") is not None:
        import capo_bedrock_agent_runtime.types.document_acl_membership

        out["allow_list"] = (
            capo_bedrock_agent_runtime.types.document_acl_membership._deserialize_json(
                data["allowList"]
            )
        )
    if data.get("denyList") is not None:
        import capo_bedrock_agent_runtime.types.document_acl_membership

        out["deny_list"] = (
            capo_bedrock_agent_runtime.types.document_acl_membership._deserialize_json(
                data["denyList"]
            )
        )
    return out
