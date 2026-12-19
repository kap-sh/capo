"""Generated from Smithy shape ``com.amazonaws.coda#AccessGroupDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.access_group_arn
    import capo_coda.types.access_group_name
    import capo_coda.types.description
    import capo_coda.types.tag_map
    import capo_coda.types.timestamp


class AccessGroupDetail(TypedDict, closed=True):
    access_group_arn: "capo_coda.types.access_group_arn.AccessGroupArn"
    """<p>The ARN of the access group.</p>"""
    name: "capo_coda.types.access_group_name.AccessGroupName"
    """<p>The name of the access group.</p>"""
    created_at: "capo_coda.types.timestamp.Timestamp"
    """<p>The date and time when the access group was created.</p>"""
    updated_at: "capo_coda.types.timestamp.Timestamp"
    """<p>The date and time when the access group was last updated.</p>"""
    description: NotRequired["capo_coda.types.description.Description"]
    """<p>A description of the access group.</p>"""
    tags: NotRequired["capo_coda.types.tag_map.TagMap"]
    """<p>The tags attached to the access group.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: AccessGroupDetail) -> dict:
    out: dict = {}
    out["AccessGroupArn"] = value["access_group_arn"]
    out["Name"] = value["name"]
    import capo_coda.types.timestamp

    out["CreatedAt"] = capo_coda.types.timestamp.serialize_aws_json_1_0(
        value["created_at"]
    )
    import capo_coda.types.timestamp

    out["UpdatedAt"] = capo_coda.types.timestamp.serialize_aws_json_1_0(
        value["updated_at"]
    )
    if "description" in value:
        out["Description"] = value["description"]
    if "tags" in value:
        import capo_coda.types.tag_map

        out["Tags"] = capo_coda.types.tag_map.serialize_aws_json_1_0(value["tags"])
    return out


def deserialize_aws_json_1_0(data: dict) -> AccessGroupDetail:
    out: AccessGroupDetail = {}  # type: ignore[typeddict-item]
    if data.get("AccessGroupArn") is not None:
        out["access_group_arn"] = data["AccessGroupArn"]
    else:
        out["access_group_arn"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("CreatedAt") is not None:
        import capo_coda.types.timestamp

        out["created_at"] = capo_coda.types.timestamp.deserialize_aws_json_1_0(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("UpdatedAt") is not None:
        import capo_coda.types.timestamp

        out["updated_at"] = capo_coda.types.timestamp.deserialize_aws_json_1_0(
            data["UpdatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Tags") is not None:
        import capo_coda.types.tag_map

        out["tags"] = capo_coda.types.tag_map.deserialize_aws_json_1_0(data["Tags"])
    return out
