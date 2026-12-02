"""Generated from Smithy shape ``com.amazonaws.assurance#GitHubConnectionConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.git_hub_account


class GitHubConnectionConfig(TypedDict, closed=True):
    account: NotRequired["capo_assurance.types.git_hub_account.GitHubAccount"]
    """<p>The name of the GitHub organization or user account to connect. You can omit it for the first connection to an account. Specify it if another environment already installed the AWS Assurance app on the account.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GitHubConnectionConfig) -> dict:
    out: dict = {}
    if "account" in value:
        out["account"] = value["account"]
    return out


def deserialize_cbor(data: dict) -> GitHubConnectionConfig:
    out: GitHubConnectionConfig = {}  # type: ignore[typeddict-item]
    if data.get("account") is not None:
        out["account"] = data["account"]
    return out
