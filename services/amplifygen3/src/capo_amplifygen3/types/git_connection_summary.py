"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GitConnectionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.git_provider


class GitConnectionSummary(TypedDict, closed=True):
    provider: "capo_amplifygen3.types.git_provider.GitProvider"
    """<p>The Git provider.</p>"""
    owner: "str"
    """<p>The account that the Git connection is for. The value depends on the provider:</p> <ul> <li> <p>For GitHub, this is the user or organization name.</p> </li> <li> <p>For GitLab, this is the user name.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def serialize_json(value: GitConnectionSummary) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.git_provider

    out["Provider"] = capo_amplifygen3.types.git_provider.serialize_json(
        value["provider"]
    )
    out["Owner"] = value["owner"]
    return out


def deserialize_json(data: dict) -> GitConnectionSummary:
    out: GitConnectionSummary = {}  # type: ignore[typeddict-item]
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
