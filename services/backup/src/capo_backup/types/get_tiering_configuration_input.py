"""Generated from Smithy shape ``com.amazonaws.backup#GetTieringConfigurationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup.types.tiering_configuration_name


class GetTieringConfigurationInput(TypedDict, closed=True):
    tiering_configuration_name: (
        "capo_backup.types.tiering_configuration_name.TieringConfigurationName"
    )
    """<p>The unique name of a tiering configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetTieringConfigurationInput) -> dict:
    out: dict = {}
    return out
