"""Generated from Smithy shape ``com.amazonaws.licensemanagerusersubscriptions#SecretsManagerCredentialsProvider``."""

from typing_extensions import NotRequired, TypedDict


class SecretsManagerCredentialsProvider(TypedDict, closed=True):
    secret_id: NotRequired["str"]
    """<p>The ID of the Secrets Manager secret that contains credentials.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SecretsManagerCredentialsProvider) -> dict:
    out: dict = {}
    if "secret_id" in value:
        out["SecretId"] = value["secret_id"]
    return out


def _deserialize_json(data: dict) -> SecretsManagerCredentialsProvider:
    out: SecretsManagerCredentialsProvider = {}  # type: ignore[typeddict-item]
    if data.get("SecretId") is not None:
        out["secret_id"] = data["SecretId"]
    return out
