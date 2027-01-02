"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#DeleteApplicationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_service_catalog_appregistry.types.application_specifier


class DeleteApplicationRequest(TypedDict, closed=True):
    application: "capo_service_catalog_appregistry.types.application_specifier.ApplicationSpecifier"
    """<p> The name, ID, or ARN of the application. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteApplicationRequest) -> dict:
    out: dict = {}
    return out
