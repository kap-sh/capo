"""Generated from Smithy shape ``com.amazonaws.appfabric#CreateAppBundleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_appfabric.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appfabric.types.app_bundle


class CreateAppBundleResponse(TypedDict, closed=True):
    app_bundle: "capo_appfabric.types.app_bundle.AppBundle"
    """<p>Contains information about an app bundle.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateAppBundleResponse:
    out: CreateAppBundleResponse = {}  # type: ignore[typeddict-item]
    if data.get("appBundle") is not None:
        import capo_appfabric.types.app_bundle

        out["app_bundle"] = capo_appfabric.types.app_bundle._deserialize_json(
            data["appBundle"]
        )
    else:
        raise DeserializationError("CreateAppBundleResponse.app_bundle required")
    return out
