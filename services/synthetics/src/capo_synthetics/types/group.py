"""Generated from Smithy shape ``com.amazonaws.synthetics#Group``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_synthetics.types.group_arn
    import capo_synthetics.types.group_name
    import capo_synthetics.types.string
    import capo_synthetics.types.tag_map
    import capo_synthetics.types.timestamp


class Group(TypedDict, closed=True):
    id: NotRequired["capo_synthetics.types.string.String"]
    """<p>The unique ID of the group.</p>"""
    name: NotRequired["capo_synthetics.types.group_name.GroupName"]
    """<p>The name of the group.</p>"""
    arn: NotRequired["capo_synthetics.types.group_arn.GroupArn"]
    """<p>The ARN of the group.</p>"""
    tags: NotRequired["capo_synthetics.types.tag_map.TagMap"]
    """<p>The list of key-value pairs that are associated with the canary.</p>"""
    created_time: NotRequired["capo_synthetics.types.timestamp.Timestamp"]
    """<p>The date and time that the group was created.</p>"""
    last_modified_time: NotRequired["capo_synthetics.types.timestamp.Timestamp"]
    """<p>The date and time that the group was most recently updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Group:
    out: Group = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Tags") is not None:
        import capo_synthetics.types.tag_map

        out["tags"] = capo_synthetics.types.tag_map._deserialize_json(data["Tags"])
    if data.get("CreatedTime") is not None:
        import capo_synthetics.types.timestamp

        out["created_time"] = capo_synthetics.types.timestamp._deserialize_json(
            data["CreatedTime"]
        )
    if data.get("LastModifiedTime") is not None:
        import capo_synthetics.types.timestamp

        out["last_modified_time"] = capo_synthetics.types.timestamp._deserialize_json(
            data["LastModifiedTime"]
        )
    return out
