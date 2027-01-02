"""Generated from Smithy shape ``com.amazonaws.glue#SourceTableConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.primary_key_list
    import capo_glue.types.source_table_fields_list
    import capo_glue.types.string128


class SourceTableConfig(TypedDict, closed=True):
    fields: NotRequired[
        "capo_glue.types.source_table_fields_list.SourceTableFieldsList"
    ]
    """<p>A list of fields used for column-level filtering. Currently unsupported.</p>"""
    filter_predicate: NotRequired["capo_glue.types.string128.String128"]
    """<p>A condition clause used for row-level filtering. Currently unsupported.</p>"""
    primary_key: NotRequired["capo_glue.types.primary_key_list.PrimaryKeyList"]
    """<p>Provide the primary key set for this table. Currently supported specifically for SAP <code>EntityOf</code> entities upon request. Contact Amazon Web Services Support to make this feature available.</p>"""
    record_update_field: NotRequired["capo_glue.types.string128.String128"]
    """<p>Incremental pull timestamp-based field. Currently unsupported.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SourceTableConfig) -> dict:
    out: dict = {}
    if "fields" in value:
        import capo_glue.types.source_table_fields_list

        out["Fields"] = (
            capo_glue.types.source_table_fields_list._serialize_aws_json_1_1(
                value["fields"]
            )
        )
    if "filter_predicate" in value:
        out["FilterPredicate"] = value["filter_predicate"]
    if "primary_key" in value:
        import capo_glue.types.primary_key_list

        out["PrimaryKey"] = capo_glue.types.primary_key_list._serialize_aws_json_1_1(
            value["primary_key"]
        )
    if "record_update_field" in value:
        out["RecordUpdateField"] = value["record_update_field"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> SourceTableConfig:
    out: SourceTableConfig = {}  # type: ignore[typeddict-item]
    if data.get("Fields") is not None:
        import capo_glue.types.source_table_fields_list

        out["fields"] = (
            capo_glue.types.source_table_fields_list._deserialize_aws_json_1_1(
                data["Fields"]
            )
        )
    if data.get("FilterPredicate") is not None:
        out["filter_predicate"] = data["FilterPredicate"]
    if data.get("PrimaryKey") is not None:
        import capo_glue.types.primary_key_list

        out["primary_key"] = capo_glue.types.primary_key_list._deserialize_aws_json_1_1(
            data["PrimaryKey"]
        )
    if data.get("RecordUpdateField") is not None:
        out["record_update_field"] = data["RecordUpdateField"]
    return out
