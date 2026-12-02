"""Generated from Smithy shape ``com.amazonaws.amplifygen3#StartAuthorizationFlowRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.git_provider


class StartAuthorizationFlowRequest(TypedDict, closed=True):
    provider: "capo_amplifygen3.types.git_provider.GitProvider"
    """<p>The Git provider.</p>"""
    redirect_url: "str"
    """<p>The AWS Management Console page to return to after authorization completes.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: StartAuthorizationFlowRequest) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.git_provider

    out["Provider"] = capo_amplifygen3.types.git_provider.serialize_json(
        value["provider"]
    )
    out["RedirectUrl"] = value["redirect_url"]
    return out


def deserialize_json(data: dict) -> StartAuthorizationFlowRequest:
    out: StartAuthorizationFlowRequest = {}  # type: ignore[typeddict-item]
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
    if data.get("RedirectUrl") is not None:
        out["redirect_url"] = data["RedirectUrl"]
    else:
        out["redirect_url"] = ""
    return out
