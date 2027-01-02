"""Generated from Smithy shape ``com.amazonaws.glue#Field``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.bool
    import capo_glue.types.custom_properties
    import capo_glue.types.entity_field_name
    import capo_glue.types.field_data_type
    import capo_glue.types.field_description
    import capo_glue.types.field_filter_operators_list
    import capo_glue.types.field_label
    import capo_glue.types.list_of_string


class Field(TypedDict, closed=True):
    field_name: NotRequired["capo_glue.types.entity_field_name.EntityFieldName"]
    """<p>A unique identifier for the field.</p>"""
    label: NotRequired["capo_glue.types.field_label.FieldLabel"]
    """<p>A readable label used for the field.</p>"""
    description: NotRequired["capo_glue.types.field_description.FieldDescription"]
    """<p>A description of the field.</p>"""
    field_type: NotRequired["capo_glue.types.field_data_type.FieldDataType"]
    """<p>The type of data in the field.</p>"""
    is_primary_key: NotRequired["capo_glue.types.bool.Bool"]
    """<p>Indicates whether this field can used as a primary key for the given entity.</p>"""
    is_nullable: NotRequired["capo_glue.types.bool.Bool"]
    """<p>Indicates whether this field can be nullable or not.</p>"""
    is_retrievable: NotRequired["capo_glue.types.bool.Bool"]
    """<p>Indicates whether this field can be added in Select clause of SQL query or whether it is retrievable or not.</p>"""
    is_filterable: NotRequired["capo_glue.types.bool.Bool"]
    """<p> Indicates whether this field can used in a filter clause (<code>WHERE</code> clause) of a SQL statement when querying data. </p>"""
    is_partitionable: NotRequired["capo_glue.types.bool.Bool"]
    """<p>Indicates whether a given field can be used in partitioning the query made to SaaS.</p>"""
    is_createable: NotRequired["capo_glue.types.bool.Bool"]
    """<p>Indicates whether this field can be created as part of a destination write.</p>"""
    is_updateable: NotRequired["capo_glue.types.bool.Bool"]
    """<p>Indicates whether this field can be updated as part of a destination write.</p>"""
    is_upsertable: NotRequired["capo_glue.types.bool.Bool"]
    """<p>Indicates whether this field can be upserted as part of a destination write.</p>"""
    is_default_on_create: NotRequired["capo_glue.types.bool.Bool"]
    """<p>Indicates whether this field is populated automatically when the object is created, such as a created at timestamp.</p>"""
    supported_values: NotRequired["capo_glue.types.list_of_string.ListOfString"]
    """<p>A list of supported values for the field.</p>"""
    supported_filter_operators: NotRequired[
        "capo_glue.types.field_filter_operators_list.FieldFilterOperatorsList"
    ]
    """<p>Indicates the support filter operators for this field.</p>"""
    parent_field: NotRequired["str"]
    """<p>A parent field name for a nested field.</p>"""
    native_data_type: NotRequired["str"]
    """<p>The data type returned by the SaaS API, such as “picklist” or “textarea” from Salesforce.</p>"""
    custom_properties: NotRequired["capo_glue.types.custom_properties.CustomProperties"]
    """<p>Optional map of keys which may be returned.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Field:
    out: Field = {}  # type: ignore[typeddict-item]
    if data.get("FieldName") is not None:
        out["field_name"] = data["FieldName"]
    if data.get("Label") is not None:
        out["label"] = data["Label"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("FieldType") is not None:
        import capo_glue.types.field_data_type

        out["field_type"] = capo_glue.types.field_data_type._deserialize_aws_json_1_1(
            data["FieldType"]
        )
    if data.get("IsPrimaryKey") is not None:
        out["is_primary_key"] = data["IsPrimaryKey"]
    if data.get("IsNullable") is not None:
        out["is_nullable"] = data["IsNullable"]
    if data.get("IsRetrievable") is not None:
        out["is_retrievable"] = data["IsRetrievable"]
    if data.get("IsFilterable") is not None:
        out["is_filterable"] = data["IsFilterable"]
    if data.get("IsPartitionable") is not None:
        out["is_partitionable"] = data["IsPartitionable"]
    if data.get("IsCreateable") is not None:
        out["is_createable"] = data["IsCreateable"]
    if data.get("IsUpdateable") is not None:
        out["is_updateable"] = data["IsUpdateable"]
    if data.get("IsUpsertable") is not None:
        out["is_upsertable"] = data["IsUpsertable"]
    if data.get("IsDefaultOnCreate") is not None:
        out["is_default_on_create"] = data["IsDefaultOnCreate"]
    if data.get("SupportedValues") is not None:
        import capo_glue.types.list_of_string

        out["supported_values"] = (
            capo_glue.types.list_of_string._deserialize_aws_json_1_1(
                data["SupportedValues"]
            )
        )
    if data.get("SupportedFilterOperators") is not None:
        import capo_glue.types.field_filter_operators_list

        out["supported_filter_operators"] = (
            capo_glue.types.field_filter_operators_list._deserialize_aws_json_1_1(
                data["SupportedFilterOperators"]
            )
        )
    if data.get("ParentField") is not None:
        out["parent_field"] = data["ParentField"]
    if data.get("NativeDataType") is not None:
        out["native_data_type"] = data["NativeDataType"]
    if data.get("CustomProperties") is not None:
        import capo_glue.types.custom_properties

        out["custom_properties"] = (
            capo_glue.types.custom_properties._deserialize_aws_json_1_1(
                data["CustomProperties"]
            )
        )
    return out
