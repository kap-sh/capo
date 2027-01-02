"""Generated from Smithy shape ``com.amazonaws.assurance#GitHubConnectionKey``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.git_hub_account


class GitHubConnectionKey(TypedDict, closed=True):
    account: "capo_assurance.types.git_hub_account.GitHubAccount"
    """<p>The name of the GitHub organization or user account. This is the <code>github.account</code> value in <code>ListEnvironmentConnections</code>.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GitHubConnectionKey) -> dict:
    out: dict = {}
    out["account"] = value["account"]
    return out
