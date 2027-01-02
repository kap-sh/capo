"""Generated from Smithy shape ``com.amazonaws.redshiftdata#TableMember``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_data.types.string


class TableMember(TypedDict, closed=True):
    name: NotRequired["capo_redshift_data.types.string.String"]
    """<p>The name of the table. </p>"""
    type: NotRequired["capo_redshift_data.types.string.String"]
    """<p>The type of the table. Possible values include TABLE, VIEW, SYSTEM TABLE, GLOBAL TEMPORARY, LOCAL TEMPORARY, ALIAS, and SYNONYM. </p>"""
    schema: NotRequired["capo_redshift_data.types.string.String"]
    """<p>The schema containing the table. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TableMember:
    out: TableMember = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("schema") is not None:
        out["schema"] = data["schema"]
    return out
