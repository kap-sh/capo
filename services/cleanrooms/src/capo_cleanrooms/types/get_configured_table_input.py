"""Generated from Smithy shape ``com.amazonaws.cleanrooms#GetConfiguredTableInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.configured_table_identifier


class GetConfiguredTableInput(TypedDict, closed=True):
    configured_table_identifier: (
        "capo_cleanrooms.types.configured_table_identifier.ConfiguredTableIdentifier"
    )
    """<p>The unique ID for the configured table to retrieve.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetConfiguredTableInput) -> dict:
    out: dict = {}
    return out
