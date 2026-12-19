"""Generated from Smithy shape ``com.amazonaws.coda#UpdateAccessGroupInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.access_group_arn
    import capo_coda.types.access_group_name
    import capo_coda.types.client_token
    import capo_coda.types.description


class UpdateAccessGroupInput(TypedDict, closed=True):
    client_token: NotRequired["capo_coda.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""
    access_group_arn: "capo_coda.types.access_group_arn.AccessGroupArn"
    """<p>The ARN of the access group to update.</p>"""
    name: NotRequired["capo_coda.types.access_group_name.AccessGroupName"]
    """<p>The new name of the access group. If you do not specify this parameter, the name does not change.</p>"""
    description: NotRequired["capo_coda.types.description.Description"]
    """<p>The new description of the access group. If you do not specify this parameter, the description does not change. Specify an empty string to remove the description.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: UpdateAccessGroupInput) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    out["AccessGroupArn"] = value["access_group_arn"]
    if "name" in value:
        out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    return out


def deserialize_aws_json_1_0(data: dict) -> UpdateAccessGroupInput:
    out: UpdateAccessGroupInput = {}  # type: ignore[typeddict-item]
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    if data.get("AccessGroupArn") is not None:
        out["access_group_arn"] = data["AccessGroupArn"]
    else:
        out["access_group_arn"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    return out
