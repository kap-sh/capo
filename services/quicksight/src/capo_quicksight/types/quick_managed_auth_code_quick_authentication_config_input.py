"""Generated from Smithy shape ``com.amazonaws.quicksight#QuickManagedAuthCodeQuickAuthenticationConfigInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.redirect_uri_list


class QuickManagedAuthCodeQuickAuthenticationConfigInput(TypedDict, closed=True):
    redirect_uris: "capo_quicksight.types.redirect_uri_list.RedirectUriList"
    """<p>The OAuth 2.0 redirect URIs of the client.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: QuickManagedAuthCodeQuickAuthenticationConfigInput) -> dict:
    out: dict = {}
    import capo_quicksight.types.redirect_uri_list

    out["RedirectUris"] = capo_quicksight.types.redirect_uri_list.serialize_json(
        value["redirect_uris"]
    )
    return out


def deserialize_json(data: dict) -> QuickManagedAuthCodeQuickAuthenticationConfigInput:
    out: QuickManagedAuthCodeQuickAuthenticationConfigInput = {}  # type: ignore[typeddict-item]
    if data.get("RedirectUris") is not None:
        import capo_quicksight.types.redirect_uri_list

        out["redirect_uris"] = capo_quicksight.types.redirect_uri_list.deserialize_json(
            data["RedirectUris"]
        )
    else:
        out["redirect_uris"] = []
    return out
