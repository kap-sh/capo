"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#DeleteApplicationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog_appregistry.types.application_summary


class DeleteApplicationResponse(TypedDict, closed=True):
    application: NotRequired[
        "capo_service_catalog_appregistry.types.application_summary.ApplicationSummary"
    ]
    """<p>Information about the deleted application.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteApplicationResponse:
    out: DeleteApplicationResponse = {}  # type: ignore[typeddict-item]
    if data.get("application") is not None:
        import capo_service_catalog_appregistry.types.application_summary

        out["application"] = (
            capo_service_catalog_appregistry.types.application_summary._deserialize_json(
                data["application"]
            )
        )
    return out
