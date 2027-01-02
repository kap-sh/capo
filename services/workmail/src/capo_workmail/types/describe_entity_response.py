"""Generated from Smithy shape ``com.amazonaws.workmail#DescribeEntityResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.entity_type
    import capo_workmail.types.string
    import capo_workmail.types.work_mail_identifier


class DescribeEntityResponse(TypedDict, closed=True):
    entity_id: NotRequired[
        "capo_workmail.types.work_mail_identifier.WorkMailIdentifier"
    ]
    """<p>The entity ID under which the entity exists.</p>"""
    name: NotRequired["capo_workmail.types.string.String"]
    """<p>Username, GroupName, or ResourceName based on entity type.</p>"""
    type: NotRequired["capo_workmail.types.entity_type.EntityType"]
    """<p>Entity type.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeEntityResponse:
    out: DescribeEntityResponse = {}  # type: ignore[typeddict-item]
    if data.get("EntityId") is not None:
        out["entity_id"] = data["EntityId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Type") is not None:
        import capo_workmail.types.entity_type

        out["type"] = capo_workmail.types.entity_type._deserialize_aws_json_1_1(
            data["Type"]
        )
    return out
