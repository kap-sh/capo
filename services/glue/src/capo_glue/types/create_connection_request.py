"""Generated from Smithy shape ``com.amazonaws.glue#CreateConnectionRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.catalog_id_string
    import capo_glue.types.connection_input
    import capo_glue.types.tags_map


class CreateConnectionRequest(TypedDict, closed=True):
    catalog_id: NotRequired["capo_glue.types.catalog_id_string.CatalogIdString"]
    """<p>The ID of the Data Catalog in which to create the connection. If none is provided, the Amazon Web Services account ID is used by default.</p>"""
    connection_input: "capo_glue.types.connection_input.ConnectionInput"
    """<p>A <code>ConnectionInput</code> object defining the connection to create.</p>"""
    tags: NotRequired["capo_glue.types.tags_map.TagsMap"]
    """<p>The tags you assign to the connection.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateConnectionRequest) -> dict:
    out: dict = {}
    if "catalog_id" in value:
        out["CatalogId"] = value["catalog_id"]
    import capo_glue.types.connection_input

    out["ConnectionInput"] = capo_glue.types.connection_input._serialize_aws_json_1_1(
        value["connection_input"]
    )
    if "tags" in value:
        import capo_glue.types.tags_map

        out["Tags"] = capo_glue.types.tags_map._serialize_aws_json_1_1(value["tags"])
    return out


def _redact_sensitive(value: CreateConnectionRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "connection_input" in value:
        import capo_glue.types.connection_input

        out["connection_input"] = capo_glue.types.connection_input._redact_sensitive(
            value["connection_input"]
        )
    return out
