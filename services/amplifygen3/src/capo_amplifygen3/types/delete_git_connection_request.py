"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DeleteGitConnectionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.git_owner_name
    import capo_amplifygen3.types.git_provider


class DeleteGitConnectionRequest(TypedDict, closed=True):
    provider: "capo_amplifygen3.types.git_provider.GitProvider"
    """<p>The Git provider.</p>"""
    owner: "capo_amplifygen3.types.git_owner_name.GitOwnerName"
    """<p>The account that the Git connection is for. The value depends on the provider:</p> <ul> <li> <p>For GitHub, specify the user or organization name.</p> </li> <li> <p>For GitLab, specify the user name.</p> </li> </ul> <p>To get this value, call ListGitConnections.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteGitConnectionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteGitConnectionRequest:
    out: DeleteGitConnectionRequest = {}  # type: ignore[typeddict-item]
    if data.get("Provider") is not None:
        import capo_amplifygen3.types.git_provider

        out["provider"] = capo_amplifygen3.types.git_provider.deserialize_json(
            data["Provider"]
        )
    else:
        import typing

        out["provider"] = typing.cast(
            "capo_amplifygen3.types.git_provider.GitProvider", ""
        )
    if data.get("Owner") is not None:
        out["owner"] = data["Owner"]
    else:
        out["owner"] = ""
    return out
