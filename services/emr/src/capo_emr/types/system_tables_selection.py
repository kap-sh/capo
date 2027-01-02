"""Generated from Smithy shape ``com.amazonaws.emr#SystemTablesSelection``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.system_tables_mode


class SystemTablesSelection(TypedDict, closed=True):
    mode: NotRequired["capo_emr.types.system_tables_mode.SystemTablesMode"]
    """<p> <code>ALL</code> enables every system table type and <code>NONE</code> disables every system table type.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SystemTablesSelection) -> dict:
    out: dict = {}
    if "mode" in value:
        import capo_emr.types.system_tables_mode

        out["Mode"] = capo_emr.types.system_tables_mode._serialize_aws_json_1_1(
            value["mode"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> SystemTablesSelection:
    out: SystemTablesSelection = {}  # type: ignore[typeddict-item]
    if data.get("Mode") is not None:
        import capo_emr.types.system_tables_mode

        out["mode"] = capo_emr.types.system_tables_mode._deserialize_aws_json_1_1(
            data["Mode"]
        )
    return out
