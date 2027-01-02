"""Generated from Smithy shape ``com.amazonaws.elasticache#SecretManagerAuthConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.string


class SecretManagerAuthConfig(TypedDict, closed=True):
    secret_arn: NotRequired["capo_elasticache.types.string.String"]
    """<p>The ARN of the secret in Secrets Manager that contains the credentials for authenticating with the source.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: SecretManagerAuthConfig, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "secret_arn" in value:
        pairs.append((f"{key_prefix}SecretArn", str(value["secret_arn"])))
