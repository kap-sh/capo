"""Generated from Smithy shape ``com.amazonaws.athena#GetTableMetadataInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.catalog_name_string
    import capo_athena.types.name_string
    import capo_athena.types.work_group_name


class GetTableMetadataInput(TypedDict, closed=True):
    catalog_name: "capo_athena.types.catalog_name_string.CatalogNameString"
    """<p>The name of the data catalog that contains the database and table metadata to return.</p>"""
    database_name: "capo_athena.types.name_string.NameString"
    """<p>The name of the database that contains the table metadata to return.</p>"""
    table_name: "capo_athena.types.name_string.NameString"
    """<p>The name of the table for which metadata is returned.</p>"""
    work_group: NotRequired["capo_athena.types.work_group_name.WorkGroupName"]
    """<p>The name of the workgroup for which the metadata is being fetched. Required if requesting an IAM Identity Center enabled Glue Data Catalog.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetTableMetadataInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetTableMetadataInput:
    out: GetTableMetadataInput = {}  # type: ignore[typeddict-item]
    return out
