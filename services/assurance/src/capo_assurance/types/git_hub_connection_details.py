"""Generated from Smithy shape ``com.amazonaws.assurance#GitHubConnectionDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.git_hub_account


class GitHubConnectionDetails(TypedDict, closed=True):
    account: "capo_assurance.types.git_hub_account.GitHubAccount"
    """<p>The name of the GitHub organization or user account that has the AWS Assurance app installed.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GitHubConnectionDetails) -> dict:
    out: dict = {}
    out["account"] = value["account"]
    return out


def deserialize_cbor(data: dict) -> GitHubConnectionDetails:
    out: GitHubConnectionDetails = {}  # type: ignore[typeddict-item]
    if data.get("account") is not None:
        out["account"] = data["account"]
    else:
        out["account"] = ""
    return out
