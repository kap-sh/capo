"""Generated from Smithy shape ``com.amazonaws.batch#RepositoryCredentials``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.string


class RepositoryCredentials(TypedDict, closed=True):
    credentials_parameter: NotRequired["capo_batch.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the secret containing the private repository credentials.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RepositoryCredentials) -> dict:
    out: dict = {}
    if "credentials_parameter" in value:
        out["credentialsParameter"] = value["credentials_parameter"]
    return out


def _deserialize_json(data: dict) -> RepositoryCredentials:
    out: RepositoryCredentials = {}  # type: ignore[typeddict-item]
    if data.get("credentialsParameter") is not None:
        out["credentials_parameter"] = data["credentialsParameter"]
    return out
