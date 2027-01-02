"""Generated from Smithy shape ``com.amazonaws.appfabric#DeleteAppBundleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appfabric.types.identifier


class DeleteAppBundleRequest(TypedDict, closed=True):
    app_bundle_identifier: "capo_appfabric.types.identifier.Identifier"
    """<p>The ID or Amazon Resource Name (ARN) of the app bundle that needs to be deleted.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteAppBundleRequest) -> dict:
    out: dict = {}
    return out
