"""Generated from Smithy shape ``com.amazonaws.acm#HttpRedirect``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.string


class HttpRedirect(TypedDict, closed=True):
    redirect_from: NotRequired["capo_acm.types.string.String"]
    """<p>The URL including the domain to be validated. The certificate authority sends <code>GET</code> requests here during validation.</p>"""
    redirect_to: NotRequired["capo_acm.types.string.String"]
    """<p>The URL hosting the validation token. <code>RedirectFrom</code> must return this content or redirect here.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> HttpRedirect:
    out: HttpRedirect = {}  # type: ignore[typeddict-item]
    if data.get("RedirectFrom") is not None:
        out["redirect_from"] = data["RedirectFrom"]
    if data.get("RedirectTo") is not None:
        out["redirect_to"] = data["RedirectTo"]
    return out
