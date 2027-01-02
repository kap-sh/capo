"""Generated from Smithy shape ``com.amazonaws.datazone#PolicyGrantMember``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.created_at
    import capo_datazone.types.created_by
    import capo_datazone.types.grant_identifier
    import capo_datazone.types.policy_grant_detail
    import capo_datazone.types.policy_grant_principal


class PolicyGrantMember(TypedDict, closed=True):
    principal: NotRequired[
        "capo_datazone.types.policy_grant_principal.PolicyGrantPrincipal"
    ]
    """<p>The principal of the policy grant member.</p>"""
    detail: NotRequired["capo_datazone.types.policy_grant_detail.PolicyGrantDetail"]
    """<p>The details of the policy grant member.</p>"""
    created_at: NotRequired["capo_datazone.types.created_at.CreatedAt"]
    """<p>Specifies the timestamp at which policy grant member was created.</p>"""
    created_by: NotRequired["capo_datazone.types.created_by.CreatedBy"]
    """<p>Specifies the user who created the policy grant member.</p>"""
    grant_id: NotRequired["capo_datazone.types.grant_identifier.GrantIdentifier"]
    """<p>The ID of the policy grant.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PolicyGrantMember:
    out: PolicyGrantMember = {}  # type: ignore[typeddict-item]
    if data.get("principal") is not None:
        import capo_datazone.types.policy_grant_principal

        out["principal"] = capo_datazone.types.policy_grant_principal._deserialize_json(
            data["principal"]
        )
    if data.get("detail") is not None:
        import capo_datazone.types.policy_grant_detail

        out["detail"] = capo_datazone.types.policy_grant_detail._deserialize_json(
            data["detail"]
        )
    if data.get("createdAt") is not None:
        import capo_datazone.types.created_at

        out["created_at"] = capo_datazone.types.created_at._deserialize_json(
            data["createdAt"]
        )
    if data.get("createdBy") is not None:
        out["created_by"] = data["createdBy"]
    if data.get("grantId") is not None:
        out["grant_id"] = data["grantId"]
    return out
