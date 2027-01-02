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
def _serialize_json(value: StartAuthorizationFlowRequest) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.git_provider

    out["Provider"] = capo_amplifygen3.types.git_provider._serialize_json(
        value["provider"]
    )
    out["RedirectUrl"] = value["redirect_url"]
    return out
