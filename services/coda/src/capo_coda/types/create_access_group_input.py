"""Generated from Smithy shape ``com.amazonaws.coda#CreateAccessGroupInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.access_group_name
    import capo_coda.types.client_token
    import capo_coda.types.description
    import capo_coda.types.tag_map


class CreateAccessGroupInput(TypedDict, closed=True):
    client_token: NotRequired["capo_coda.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""
    name: "capo_coda.types.access_group_name.AccessGroupName"
    """<p>The name of the access group. Names do not have to be unique.</p>"""
    description: NotRequired["capo_coda.types.description.Description"]
    """<p>A description of the access group.</p>"""
    tags: NotRequired["capo_coda.types.tag_map.TagMap"]
    """<p>The tags to attach to the access group.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CreateAccessGroupInput) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    if "tags" in value:
        import capo_coda.types.tag_map

        out["Tags"] = capo_coda.types.tag_map.serialize_aws_json_1_0(value["tags"])
    return out


def deserialize_aws_json_1_0(data: dict) -> CreateAccessGroupInput:
    out: CreateAccessGroupInput = {}  # type: ignore[typeddict-item]
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Tags") is not None:
        import capo_coda.types.tag_map

        out["tags"] = capo_coda.types.tag_map.deserialize_aws_json_1_0(data["Tags"])
    return out
