"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#CreateScopeInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_network_security_manager.types.description
    import capo_network_security_manager.types.idempotency_token
    import capo_network_security_manager.types.is_published
    import capo_network_security_manager.types.scope_configuration
    import capo_network_security_manager.types.scope_name
    import capo_network_security_manager.types.specialized_scope_type
    import capo_network_security_manager.types.tag_map


class CreateScopeInput(TypedDict, closed=True):
    client_token: NotRequired[
        "capo_network_security_manager.types.idempotency_token.IdempotencyToken"
    ]
    """<p>A unique, case-sensitive token that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token and the same parameters, the service returns the result of the original successful request.</p>"""
    scope_name: "capo_network_security_manager.types.scope_name.ScopeName"
    """<p>The name of the scope.</p>"""
    scope_description: NotRequired[
        "capo_network_security_manager.types.description.Description"
    ]
    """<p>A description of the scope.</p>"""
    scope_configuration: (
        "capo_network_security_manager.types.scope_configuration.ScopeConfiguration"
    )
    """<p>The configuration that defines which accounts and resources are in scope.</p>"""
    specialized_scope_type: NotRequired[
        "capo_network_security_manager.types.specialized_scope_type.SpecializedScopeType"
    ]
    """<p>The specialized type of the scope. Omit this value to create a standard scope that you can associate with a deployment. Set it to create a scope that is built for one specific purpose: a specialized scope can be used only for the purpose that its type defines, is validated against that use, and can't be associated with a deployment. This value is set when the scope is created and can't be changed.</p>"""
    is_published: NotRequired[
        "capo_network_security_manager.types.is_published.IsPublished"
    ]
    """<p>Specifies whether to publish the resource. When <code>true</code>, the resource is saved in published (<code>ACTIVE</code>) state. When <code>false</code>, it is saved as a draft (<code>DRAFT</code>). Default: <code>true</code>.</p>"""
    tags: NotRequired["capo_network_security_manager.types.tag_map.TagMap"]
    """<p>The tags to add to the resource when it is created.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateScopeInput) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    out["scopeName"] = value["scope_name"]
    if "scope_description" in value:
        out["scopeDescription"] = value["scope_description"]
    import capo_network_security_manager.types.scope_configuration

    out["scopeConfiguration"] = (
        capo_network_security_manager.types.scope_configuration._serialize_json(
            value["scope_configuration"]
        )
    )
    if "specialized_scope_type" in value:
        import capo_network_security_manager.types.specialized_scope_type

        out["specializedScopeType"] = (
            capo_network_security_manager.types.specialized_scope_type._serialize_json(
                value["specialized_scope_type"]
            )
        )
    if "is_published" in value:
        out["isPublished"] = value["is_published"]
    if "tags" in value:
        import capo_network_security_manager.types.tag_map

        out["tags"] = capo_network_security_manager.types.tag_map._serialize_json(
            value["tags"]
        )
    return out
