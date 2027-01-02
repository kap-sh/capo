"""Generated from Smithy shape ``com.amazonaws.ssoadmin#ResourceServerConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.resource_server_scopes


class ResourceServerConfig(TypedDict, closed=True):
    scopes: NotRequired[
        "capo_sso_admin.types.resource_server_scopes.ResourceServerScopes"
    ]
    """<p>A list of the IAM Identity Center access scopes that are associated with this resource server.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResourceServerConfig:
    out: ResourceServerConfig = {}  # type: ignore[typeddict-item]
    if data.get("Scopes") is not None:
        import capo_sso_admin.types.resource_server_scopes

        out["scopes"] = (
            capo_sso_admin.types.resource_server_scopes._deserialize_aws_json_1_1(
                data["Scopes"]
            )
        )
    return out
