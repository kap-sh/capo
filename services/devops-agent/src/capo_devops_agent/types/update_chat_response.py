"""Generated from Smithy shape ``com.amazonaws.devopsagent#UpdateChatResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_devops_agent.types.chat_archive_status
    import capo_devops_agent.types.resource_id


class UpdateChatResponse(TypedDict, closed=True):
    execution_id: "capo_devops_agent.types.resource_id.ResourceId"
    """<p>The unique identifier of the updated chat execution.</p>"""
    summary: NotRequired["str"]
    """<p>The summary of the chat execution after the update.</p>"""
    updated_at: "datetime.datetime"
    """<p>The date and time at which the chat execution was last updated.</p>"""
    archive_status: "capo_devops_agent.types.chat_archive_status.ChatArchiveStatus"
    """<p>The archive status of the chat execution after the update.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateChatResponse:
    out: UpdateChatResponse = {}  # type: ignore[typeddict-item]
    if data.get("executionId") is not None:
        out["execution_id"] = data["executionId"]
    else:
        out["execution_id"] = ""
    if data.get("summary") is not None:
        out["summary"] = data["summary"]
    if data.get("updatedAt") is not None:
        import capo_devops_agent.types._prelude.timestamp

        out["updated_at"] = (
            capo_devops_agent.types._prelude.timestamp._deserialize_json(
                data["updatedAt"]
            )
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("archiveStatus") is not None:
        import capo_devops_agent.types.chat_archive_status

        out["archive_status"] = (
            capo_devops_agent.types.chat_archive_status._deserialize_json(
                data["archiveStatus"]
            )
        )
    else:
        import typing

        out["archive_status"] = typing.cast(
            "capo_devops_agent.types.chat_archive_status.ChatArchiveStatus", ""
        )
    return out
