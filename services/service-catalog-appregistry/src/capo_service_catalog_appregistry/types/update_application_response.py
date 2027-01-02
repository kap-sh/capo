"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#UpdateApplicationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog_appregistry.types.application


class UpdateApplicationResponse(TypedDict, closed=True):
    application: NotRequired[
        "capo_service_catalog_appregistry.types.application.Application"
    ]
    """<p>The updated information of the application.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateApplicationResponse:
    out: UpdateApplicationResponse = {}  # type: ignore[typeddict-item]
    if data.get("application") is not None:
        import capo_service_catalog_appregistry.types.application

        out["application"] = (
            capo_service_catalog_appregistry.types.application._deserialize_json(
                data["application"]
            )
        )
    return out
