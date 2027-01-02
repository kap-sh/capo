"""Generated from Smithy shape ``com.amazonaws.workmail#GetDefaultRetentionPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.folder_configurations
    import capo_workmail.types.short_string
    import capo_workmail.types.string


class GetDefaultRetentionPolicyResponse(TypedDict, closed=True):
    id: NotRequired["capo_workmail.types.short_string.ShortString"]
    """<p>The retention policy ID.</p>"""
    name: NotRequired["capo_workmail.types.short_string.ShortString"]
    """<p>The retention policy name.</p>"""
    description: NotRequired["capo_workmail.types.string.String"]
    """<p>The retention policy description.</p>"""
    folder_configurations: NotRequired[
        "capo_workmail.types.folder_configurations.FolderConfigurations"
    ]
    """<p>The retention policy folder configurations.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetDefaultRetentionPolicyResponse:
    out: GetDefaultRetentionPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("FolderConfigurations") is not None:
        import capo_workmail.types.folder_configurations

        out["folder_configurations"] = (
            capo_workmail.types.folder_configurations._deserialize_aws_json_1_1(
                data["FolderConfigurations"]
            )
        )
    return out
