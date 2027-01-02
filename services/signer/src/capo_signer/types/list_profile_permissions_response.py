"""Generated from Smithy shape ``com.amazonaws.signer#ListProfilePermissionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_signer.types.permissions
    import capo_signer.types.policy_size_bytes
    import capo_signer.types.string


class ListProfilePermissionsResponse(TypedDict, closed=True):
    revision_id: NotRequired["capo_signer.types.string.String"]
    """<p>The identifier for the current revision of profile permissions.</p>"""
    policy_size_bytes: "capo_signer.types.policy_size_bytes.PolicySizeBytes"
    """<p>Total size of the policy associated with the Signing Profile in bytes.</p>"""
    permissions: NotRequired["capo_signer.types.permissions.Permissions"]
    """<p>List of permissions associated with the Signing Profile.</p>"""
    next_token: NotRequired["capo_signer.types.string.String"]
    """<p>String for specifying the next set of paginated results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListProfilePermissionsResponse:
    out: ListProfilePermissionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("revisionId") is not None:
        out["revision_id"] = data["revisionId"]
    if data.get("policySizeBytes") is not None:
        out["policy_size_bytes"] = data["policySizeBytes"]
    else:
        out["policy_size_bytes"] = 0
    if data.get("permissions") is not None:
        import capo_signer.types.permissions

        out["permissions"] = capo_signer.types.permissions._deserialize_json(
            data["permissions"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
