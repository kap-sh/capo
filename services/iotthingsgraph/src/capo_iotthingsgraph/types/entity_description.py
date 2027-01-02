"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#EntityDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.arn
    import capo_iotthingsgraph.types.definition_document
    import capo_iotthingsgraph.types.entity_type
    import capo_iotthingsgraph.types.timestamp
    import capo_iotthingsgraph.types.urn


class EntityDescription(TypedDict, closed=True):
    id: NotRequired["capo_iotthingsgraph.types.urn.Urn"]
    """<p>The entity ID.</p>"""
    arn: NotRequired["capo_iotthingsgraph.types.arn.Arn"]
    """<p>The entity ARN.</p>"""
    type: NotRequired["capo_iotthingsgraph.types.entity_type.EntityType"]
    """<p>The entity type.</p>"""
    created_at: NotRequired["capo_iotthingsgraph.types.timestamp.Timestamp"]
    """<p>The time at which the entity was created.</p>"""
    definition: NotRequired[
        "capo_iotthingsgraph.types.definition_document.DefinitionDocument"
    ]
    """<p>The definition document of the entity.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EntityDescription:
    out: EntityDescription = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("type") is not None:
        import capo_iotthingsgraph.types.entity_type

        out["type"] = capo_iotthingsgraph.types.entity_type._deserialize_aws_json_1_1(
            data["type"]
        )
    if data.get("createdAt") is not None:
        import capo_iotthingsgraph.types.timestamp

        out["created_at"] = (
            capo_iotthingsgraph.types.timestamp._deserialize_aws_json_1_1(
                data["createdAt"]
            )
        )
    if data.get("definition") is not None:
        import capo_iotthingsgraph.types.definition_document

        out["definition"] = (
            capo_iotthingsgraph.types.definition_document._deserialize_aws_json_1_1(
                data["definition"]
            )
        )
    return out
