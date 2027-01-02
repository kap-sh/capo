"""Generated from Smithy shape ``com.amazonaws.qbusiness#DocumentAcl``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.document_acl_membership


class DocumentAcl(TypedDict, closed=True):
    allowlist: NotRequired[
        "capo_qbusiness.types.document_acl_membership.DocumentAclMembership"
    ]
    """<p>The allowlist conditions for the document. Users or groups matching these conditions are granted access to the document.</p>"""
    deny_list: NotRequired[
        "capo_qbusiness.types.document_acl_membership.DocumentAclMembership"
    ]
    """<p>The denylist conditions for the document. Users or groups matching these conditions are denied access to the document, overriding allowlist permissions.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DocumentAcl:
    out: DocumentAcl = {}  # type: ignore[typeddict-item]
    if data.get("allowlist") is not None:
        import capo_qbusiness.types.document_acl_membership

        out["allowlist"] = (
            capo_qbusiness.types.document_acl_membership._deserialize_json(
                data["allowlist"]
            )
        )
    if data.get("denyList") is not None:
        import capo_qbusiness.types.document_acl_membership

        out["deny_list"] = (
            capo_qbusiness.types.document_acl_membership._deserialize_json(
                data["denyList"]
            )
        )
    return out
