"""Generated from Smithy shape ``com.amazonaws.athena#DeleteSystemTableConfigurationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_athena.types.system_table_name


class DeleteSystemTableConfigurationInput(TypedDict, closed=True):
    table_name: "capo_athena.types.system_table_name.SystemTableName"
    """<p>The system table configuration to delete. The only accepted value is <code>ALL</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteSystemTableConfigurationInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteSystemTableConfigurationInput:
    out: DeleteSystemTableConfigurationInput = {}  # type: ignore[typeddict-item]
    if data.get("TableName") is not None:
        import capo_athena.types.system_table_name

        out["table_name"] = capo_athena.types.system_table_name.deserialize_json(
            data["TableName"]
        )
    else:
        import typing

        out["table_name"] = typing.cast(
            "capo_athena.types.system_table_name.SystemTableName", ""
        )
    return out
