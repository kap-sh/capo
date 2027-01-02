"""Generated from Smithy shape ``com.amazonaws.customerprofiles#CreateRecommenderSchemaResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.arn
    import capo_customer_profiles.types.name
    import capo_customer_profiles.types.recommender_schema_fields
    import capo_customer_profiles.types.recommender_schema_status
    import capo_customer_profiles.types.tag_map
    import capo_customer_profiles.types.timestamp


class CreateRecommenderSchemaResponse(TypedDict, closed=True):
    recommender_schema_arn: "capo_customer_profiles.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the recommender schema.</p>"""
    recommender_schema_name: "capo_customer_profiles.types.name.name"
    """<p>The name of the recommender schema.</p>"""
    fields: (
        "capo_customer_profiles.types.recommender_schema_fields.RecommenderSchemaFields"
    )
    """<p>A map of dataset type to column definitions included in the schema.</p>"""
    created_at: "capo_customer_profiles.types.timestamp.timestamp"
    """<p>The timestamp of when the recommender schema was created.</p>"""
    status: (
        "capo_customer_profiles.types.recommender_schema_status.RecommenderSchemaStatus"
    )
    """<p>The status of the recommender schema.</p>"""
    tags: NotRequired["capo_customer_profiles.types.tag_map.TagMap"]
    """<p>The tags used to organize, track, or control access for this resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateRecommenderSchemaResponse:
    out: CreateRecommenderSchemaResponse = {}  # type: ignore[typeddict-item]
    if data.get("RecommenderSchemaArn") is not None:
        out["recommender_schema_arn"] = data["RecommenderSchemaArn"]
    else:
        out["recommender_schema_arn"] = ""
    if data.get("RecommenderSchemaName") is not None:
        out["recommender_schema_name"] = data["RecommenderSchemaName"]
    else:
        out["recommender_schema_name"] = ""
    if data.get("Fields") is not None:
        import capo_customer_profiles.types.recommender_schema_fields

        out["fields"] = (
            capo_customer_profiles.types.recommender_schema_fields._deserialize_json(
                data["Fields"]
            )
        )
    else:
        out["fields"] = {}
    if data.get("CreatedAt") is not None:
        import capo_customer_profiles.types.timestamp

        out["created_at"] = capo_customer_profiles.types.timestamp._deserialize_json(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("Status") is not None:
        import capo_customer_profiles.types.recommender_schema_status

        out["status"] = (
            capo_customer_profiles.types.recommender_schema_status._deserialize_json(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_customer_profiles.types.recommender_schema_status.RecommenderSchemaStatus",
            "",
        )
    if data.get("Tags") is not None:
        import capo_customer_profiles.types.tag_map

        out["tags"] = capo_customer_profiles.types.tag_map._deserialize_json(
            data["Tags"]
        )
    return out
