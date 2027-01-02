"""Generated from Smithy shape ``com.amazonaws.cleanrooms#BatchGetSchemaOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.batch_get_schema_error_list
    import capo_cleanrooms.types.schema_list


class BatchGetSchemaOutput(TypedDict, closed=True):
    schemas: "capo_cleanrooms.types.schema_list.SchemaList"
    """<p>The retrieved list of schemas.</p>"""
    errors: "capo_cleanrooms.types.batch_get_schema_error_list.BatchGetSchemaErrorList"
    """<p>Error reasons for schemas that could not be retrieved. One error is returned for every schema that could not be retrieved.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchGetSchemaOutput:
    out: BatchGetSchemaOutput = {}  # type: ignore[typeddict-item]
    if data.get("schemas") is not None:
        import capo_cleanrooms.types.schema_list

        out["schemas"] = capo_cleanrooms.types.schema_list._deserialize_json(
            data["schemas"]
        )
    else:
        out["schemas"] = []
    if data.get("errors") is not None:
        import capo_cleanrooms.types.batch_get_schema_error_list

        out["errors"] = (
            capo_cleanrooms.types.batch_get_schema_error_list._deserialize_json(
                data["errors"]
            )
        )
    else:
        out["errors"] = []
    return out
