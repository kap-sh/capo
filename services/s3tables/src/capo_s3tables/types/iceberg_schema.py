"""Generated from Smithy shape ``com.amazonaws.s3tables#IcebergSchema``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.schema_field_list


class IcebergSchema(TypedDict, closed=True):
    fields: "capo_s3tables.types.schema_field_list.SchemaFieldList"
    """<p>The schema fields for the table</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IcebergSchema) -> dict:
    out: dict = {}
    import capo_s3tables.types.schema_field_list

    out["fields"] = capo_s3tables.types.schema_field_list._serialize_json(
        value["fields"]
    )
    return out
