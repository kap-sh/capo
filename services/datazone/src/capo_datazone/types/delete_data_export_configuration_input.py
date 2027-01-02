"""Generated from Smithy shape ``com.amazonaws.datazone#DeleteDataExportConfigurationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.domain_id


class DeleteDataExportConfigurationInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The domain ID for which you want to delete the data export configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteDataExportConfigurationInput) -> dict:
    out: dict = {}
    return out
