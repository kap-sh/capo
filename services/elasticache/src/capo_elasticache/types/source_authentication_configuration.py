"""Generated from Smithy shape ``com.amazonaws.elasticache#SourceAuthenticationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.secret_manager_auth_config


class SourceAuthenticationConfiguration(TypedDict, closed=True):
    secret_manager_config: NotRequired[
        "capo_elasticache.types.secret_manager_auth_config.SecretManagerAuthConfig"
    ]
    """<p>The Secrets Manager configuration used for authenticating with the source during migration.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: SourceAuthenticationConfiguration, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "secret_manager_config" in value:
        import capo_elasticache.types.secret_manager_auth_config

        capo_elasticache.types.secret_manager_auth_config._serialize_query(
            value["secret_manager_config"], pairs, f"{key_prefix}SecretManagerConfig"
        )
