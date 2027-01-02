"""Generated from Smithy shape ``com.amazonaws.glue#S3CatalogHudiSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.additional_options
    import capo_glue.types.enclosed_in_string_property
    import capo_glue.types.glue_schemas
    import capo_glue.types.node_name


class S3CatalogHudiSource(TypedDict, closed=True):
    name: "capo_glue.types.node_name.NodeName"
    """<p>The name of the Hudi data source.</p>"""
    database: "capo_glue.types.enclosed_in_string_property.EnclosedInStringProperty"
    """<p>The name of the database to read from.</p>"""
    table: "capo_glue.types.enclosed_in_string_property.EnclosedInStringProperty"
    """<p>The name of the table in the database to read from.</p>"""
    additional_hudi_options: NotRequired[
        "capo_glue.types.additional_options.AdditionalOptions"
    ]
    """<p>Specifies additional connection options.</p>"""
    output_schemas: NotRequired["capo_glue.types.glue_schemas.GlueSchemas"]
    """<p>Specifies the data schema for the Hudi source.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: S3CatalogHudiSource) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    out["Database"] = value["database"]
    out["Table"] = value["table"]
    if "additional_hudi_options" in value:
        import capo_glue.types.additional_options

        out["AdditionalHudiOptions"] = (
            capo_glue.types.additional_options._serialize_aws_json_1_1(
                value["additional_hudi_options"]
            )
        )
    if "output_schemas" in value:
        import capo_glue.types.glue_schemas

        out["OutputSchemas"] = capo_glue.types.glue_schemas._serialize_aws_json_1_1(
            value["output_schemas"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> S3CatalogHudiSource:
    out: S3CatalogHudiSource = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Database") is not None:
        out["database"] = data["Database"]
    else:
        out["database"] = ""
    if data.get("Table") is not None:
        out["table"] = data["Table"]
    else:
        out["table"] = ""
    if data.get("AdditionalHudiOptions") is not None:
        import capo_glue.types.additional_options

        out["additional_hudi_options"] = (
            capo_glue.types.additional_options._deserialize_aws_json_1_1(
                data["AdditionalHudiOptions"]
            )
        )
    if data.get("OutputSchemas") is not None:
        import capo_glue.types.glue_schemas

        out["output_schemas"] = capo_glue.types.glue_schemas._deserialize_aws_json_1_1(
            data["OutputSchemas"]
        )
    return out
