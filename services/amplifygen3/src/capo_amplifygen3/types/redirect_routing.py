"""Generated from Smithy shape ``com.amazonaws.amplifygen3#RedirectRouting``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.redirect_status_code
    import capo_amplifygen3.types.redirect_target_url


class RedirectRouting(TypedDict, closed=True):
    target_url: "capo_amplifygen3.types.redirect_target_url.RedirectTargetUrl"
    """<p>The URL to redirect requests to.</p>"""
    status_code: "capo_amplifygen3.types.redirect_status_code.RedirectStatusCode"
    """<p>The HTTP status code to return for the redirect.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RedirectRouting) -> dict:
    out: dict = {}
    out["TargetUrl"] = value["target_url"]
    import capo_amplifygen3.types.redirect_status_code

    out["StatusCode"] = capo_amplifygen3.types.redirect_status_code._serialize_json(
        value["status_code"]
    )
    return out


def _deserialize_json(data: dict) -> RedirectRouting:
    out: RedirectRouting = {}  # type: ignore[typeddict-item]
    if data.get("TargetUrl") is not None:
        out["target_url"] = data["TargetUrl"]
    else:
        out["target_url"] = ""
    if data.get("StatusCode") is not None:
        import capo_amplifygen3.types.redirect_status_code

        out["status_code"] = (
            capo_amplifygen3.types.redirect_status_code._deserialize_json(
                data["StatusCode"]
            )
        )
    else:
        import typing

        out["status_code"] = typing.cast(
            "capo_amplifygen3.types.redirect_status_code.RedirectStatusCode", ""
        )
    return out
