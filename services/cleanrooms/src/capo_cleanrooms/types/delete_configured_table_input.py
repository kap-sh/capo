"""Generated from Smithy shape ``com.amazonaws.cleanrooms#DeleteConfiguredTableInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.configured_table_identifier


class DeleteConfiguredTableInput(TypedDict, closed=True):
    configured_table_identifier: (
        "capo_cleanrooms.types.configured_table_identifier.ConfiguredTableIdentifier"
    )
    """<p>The unique ID for the configured table to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteConfiguredTableInput) -> dict:
    out: dict = {}
    return out
