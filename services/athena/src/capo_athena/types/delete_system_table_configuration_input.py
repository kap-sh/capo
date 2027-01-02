"""Generated from Smithy shape ``com.amazonaws.athena#DeleteSystemTableConfigurationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_athena.types.system_table_name


class DeleteSystemTableConfigurationInput(TypedDict, closed=True):
    table_name: "capo_athena.types.system_table_name.SystemTableName"
    """<p>The system table configuration to delete. The only accepted value is <code>ALL</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteSystemTableConfigurationInput) -> dict:
    out: dict = {}
    return out
