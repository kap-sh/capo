"""Generated from Smithy shape ``com.amazonaws.dataexchange#RedshiftDataShareDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dataexchange.types.__string


class RedshiftDataShareDetails(TypedDict, closed=True):
    arn: "capo_dataexchange.types.__string.__string"
    """<p>The ARN of the underlying Redshift data share that is being affected by this notification.</p>"""
    database: "capo_dataexchange.types.__string.__string"
    """<p>The database name in the Redshift data share that is being affected by this notification.</p>"""
    function: NotRequired["capo_dataexchange.types.__string.__string"]
    """<p>A function name in the Redshift database that is being affected by this notification.</p>"""
    table: NotRequired["capo_dataexchange.types.__string.__string"]
    """<p>A table name in the Redshift database that is being affected by this notification.</p>"""
    schema: NotRequired["capo_dataexchange.types.__string.__string"]
    """<p>A schema name in the Redshift database that is being affected by this notification.</p>"""
    view: NotRequired["capo_dataexchange.types.__string.__string"]
    """<p>A view name in the Redshift database that is being affected by this notification.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RedshiftDataShareDetails) -> dict:
    out: dict = {}
    out["Arn"] = value["arn"]
    out["Database"] = value["database"]
    if "function" in value:
        out["Function"] = value["function"]
    if "table" in value:
        out["Table"] = value["table"]
    if "schema" in value:
        out["Schema"] = value["schema"]
    if "view" in value:
        out["View"] = value["view"]
    return out
