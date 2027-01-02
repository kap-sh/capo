"""Generated from Smithy shape ``com.amazonaws.connect#Application``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.application_permissions
    import capo_connect.types.application_type
    import capo_connect.types.namespace


class Application(TypedDict, closed=True):
    namespace: NotRequired["capo_connect.types.namespace.Namespace"]
    """<p>Namespace of the application that you want to give access to.</p>"""
    application_permissions: NotRequired[
        "capo_connect.types.application_permissions.ApplicationPermissions"
    ]
    """<p>The permissions that the agent is granted on the application. For third-party applications, only the <code>ACCESS</code> permission is supported. For MCP Servers, the permissions are tool Identifiers accepted by MCP Server. </p>"""
    type: NotRequired["capo_connect.types.application_type.ApplicationType"]
    """<p> Type of Application. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Application) -> dict:
    out: dict = {}
    if "namespace" in value:
        out["Namespace"] = value["namespace"]
    if "application_permissions" in value:
        import capo_connect.types.application_permissions

        out["ApplicationPermissions"] = (
            capo_connect.types.application_permissions._serialize_json(
                value["application_permissions"]
            )
        )
    if "type" in value:
        import capo_connect.types.application_type

        out["Type"] = capo_connect.types.application_type._serialize_json(value["type"])
    return out


def _deserialize_json(data: dict) -> Application:
    out: Application = {}  # type: ignore[typeddict-item]
    if data.get("Namespace") is not None:
        out["namespace"] = data["Namespace"]
    if data.get("ApplicationPermissions") is not None:
        import capo_connect.types.application_permissions

        out["application_permissions"] = (
            capo_connect.types.application_permissions._deserialize_json(
                data["ApplicationPermissions"]
            )
        )
    if data.get("Type") is not None:
        import capo_connect.types.application_type

        out["type"] = capo_connect.types.application_type._deserialize_json(
            data["Type"]
        )
    return out
