"""Generated from Smithy shape ``com.amazonaws.athena#GetSystemTableConfigurationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_athena.types.system_table_name


class GetSystemTableConfigurationInput(TypedDict, closed=True):
    table_name: "capo_athena.types.system_table_name.SystemTableName"
    """<p>The system table configuration to retrieve. The only accepted value is <code>ALL</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetSystemTableConfigurationInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetSystemTableConfigurationInput:
    out: GetSystemTableConfigurationInput = {}  # type: ignore[typeddict-item]
    return out
