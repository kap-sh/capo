"""Generated from Smithy shape ``com.amazonaws.ssoadmin#GetApplicationAccessScopeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.scope
    import capo_sso_admin.types.scope_targets


class GetApplicationAccessScopeResponse(TypedDict, closed=True):
    scope: "capo_sso_admin.types.scope.Scope"
    """<p>The name of the access scope that can be used with the authorized targets.</p>"""
    authorized_targets: NotRequired["capo_sso_admin.types.scope_targets.ScopeTargets"]
    """<p>An array of authorized targets associated with this access scope.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetApplicationAccessScopeResponse:
    out: GetApplicationAccessScopeResponse = {}  # type: ignore[typeddict-item]
    if data.get("Scope") is not None:
        out["scope"] = data["Scope"]
    else:
        out["scope"] = ""
    if data.get("AuthorizedTargets") is not None:
        import capo_sso_admin.types.scope_targets

        out["authorized_targets"] = (
            capo_sso_admin.types.scope_targets._deserialize_aws_json_1_1(
                data["AuthorizedTargets"]
            )
        )
    return out
