"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#ScopeSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_network_security_manager.types.date_timestamp
    import capo_network_security_manager.types.entity_status
    import capo_network_security_manager.types.entity_version
    import capo_network_security_manager.types.has_published_version
    import capo_network_security_manager.types.scope_arn
    import capo_network_security_manager.types.scope_id
    import capo_network_security_manager.types.scope_name
    import capo_network_security_manager.types.specialized_scope_type


class ScopeSummary(TypedDict, closed=True):
    scope_id: "capo_network_security_manager.types.scope_id.ScopeId"
    """<p>The service-generated id of the scope.</p>"""
    scope_arn: "capo_network_security_manager.types.scope_arn.ScopeArn"
    """<p>The Amazon Resource Name (ARN) of the scope.</p>"""
    scope_name: NotRequired["capo_network_security_manager.types.scope_name.ScopeName"]
    """<p>The name of the scope.</p>"""
    specialized_scope_type: NotRequired[
        "capo_network_security_manager.types.specialized_scope_type.SpecializedScopeType"
    ]
    """<p>The specialized type of the scope, if the scope is built for one specific purpose. A scope with no <code>specializedScopeType</code> is a standard scope that you can associate with a deployment. A specialized scope can be used only for the purpose that its type defines and can't be associated with a deployment. This value is set when the scope is created and can't be changed.</p>"""
    status: NotRequired[
        "capo_network_security_manager.types.entity_status.EntityStatus"
    ]
    """<p>The current status of the resource: <code>DRAFT</code> (unpublished, editable), <code>ACTIVE</code> (published, in use), or <code>DISABLED</code> (deactivated; changes cannot be published until the resource is re-enabled).</p>"""
    version: NotRequired[
        "capo_network_security_manager.types.entity_version.EntityVersion"
    ]
    """<p>The version of the resource.</p>"""
    has_published_version: NotRequired[
        "capo_network_security_manager.types.has_published_version.HasPublishedVersion"
    ]
    """<p>Specifies whether a published version of the resource exists.</p>"""
    updated_at: NotRequired[
        "capo_network_security_manager.types.date_timestamp.DateTimestamp"
    ]
    """<p>The time when the resource was last updated. For a snapshot, this is the time when the snapshot was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ScopeSummary:
    out: ScopeSummary = {}  # type: ignore[typeddict-item]
    if data.get("scopeId") is not None:
        out["scope_id"] = data["scopeId"]
    else:
        out["scope_id"] = ""
    if data.get("scopeArn") is not None:
        out["scope_arn"] = data["scopeArn"]
    else:
        out["scope_arn"] = ""
    if data.get("scopeName") is not None:
        out["scope_name"] = data["scopeName"]
    if data.get("specializedScopeType") is not None:
        import capo_network_security_manager.types.specialized_scope_type

        out["specialized_scope_type"] = (
            capo_network_security_manager.types.specialized_scope_type._deserialize_json(
                data["specializedScopeType"]
            )
        )
    if data.get("status") is not None:
        import capo_network_security_manager.types.entity_status

        out["status"] = (
            capo_network_security_manager.types.entity_status._deserialize_json(
                data["status"]
            )
        )
    if data.get("version") is not None:
        out["version"] = data["version"]
    if data.get("hasPublishedVersion") is not None:
        out["has_published_version"] = data["hasPublishedVersion"]
    if data.get("updatedAt") is not None:
        import capo_network_security_manager.types.date_timestamp

        out["updated_at"] = (
            capo_network_security_manager.types.date_timestamp._deserialize_json(
                data["updatedAt"]
            )
        )
    return out
