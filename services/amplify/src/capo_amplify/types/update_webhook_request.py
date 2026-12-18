"""Generated from Smithy shape ``com.amazonaws.amplify#UpdateWebhookRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplify.types.branch_name
    import capo_amplify.types.description
    import capo_amplify.types.webhook_id


class UpdateWebhookRequest(TypedDict, closed=True):
    webhook_id: "capo_amplify.types.webhook_id.WebhookId"
    """<p>The unique ID for a webhook. </p>"""
    branch_name: NotRequired["capo_amplify.types.branch_name.BranchName"]
    """<p>The name for a branch that is part of an Amplify app. </p>"""
    description: NotRequired["capo_amplify.types.description.Description"]
    """<p>The description for a webhook. </p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateWebhookRequest) -> dict:
    out: dict = {}
    if "branch_name" in value:
        out["branchName"] = value["branch_name"]
    if "description" in value:
        out["description"] = value["description"]
    return out


def deserialize_json(data: dict) -> UpdateWebhookRequest:
    out: UpdateWebhookRequest = {}  # type: ignore[typeddict-item]
    if data.get("webhookId") is not None:
        out["webhook_id"] = data["webhookId"]
    else:
        out["webhook_id"] = ""
    if data.get("branchName") is not None:
        out["branch_name"] = data["branchName"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    return out
