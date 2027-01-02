"""Generated from Smithy shape ``com.amazonaws.personalize#DatasetSchema``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.arn
    import capo_personalize.types.avro_schema
    import capo_personalize.types.date
    import capo_personalize.types.domain
    import capo_personalize.types.name


class DatasetSchema(TypedDict, closed=True):
    name: NotRequired["capo_personalize.types.name.Name"]
    """<p>The name of the schema.</p>"""
    schema_arn: NotRequired["capo_personalize.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the schema.</p>"""
    schema: NotRequired["capo_personalize.types.avro_schema.AvroSchema"]
    """<p>The schema.</p>"""
    creation_date_time: NotRequired["capo_personalize.types.date.Date"]
    """<p>The date and time (in Unix time) that the schema was created.</p>"""
    last_updated_date_time: NotRequired["capo_personalize.types.date.Date"]
    """<p>The date and time (in Unix time) that the schema was last updated.</p>"""
    domain: NotRequired["capo_personalize.types.domain.Domain"]
    """<p>The domain of a schema that you created for a dataset in a Domain dataset group.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DatasetSchema:
    out: DatasetSchema = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("schemaArn") is not None:
        out["schema_arn"] = data["schemaArn"]
    if data.get("schema") is not None:
        out["schema"] = data["schema"]
    if data.get("creationDateTime") is not None:
        import capo_personalize.types.date

        out["creation_date_time"] = (
            capo_personalize.types.date._deserialize_aws_json_1_1(
                data["creationDateTime"]
            )
        )
    if data.get("lastUpdatedDateTime") is not None:
        import capo_personalize.types.date

        out["last_updated_date_time"] = (
            capo_personalize.types.date._deserialize_aws_json_1_1(
                data["lastUpdatedDateTime"]
            )
        )
    if data.get("domain") is not None:
        import capo_personalize.types.domain

        out["domain"] = capo_personalize.types.domain._deserialize_aws_json_1_1(
            data["domain"]
        )
    return out
