"""Generated from Smithy shape ``com.amazonaws.securityagent#IssueDestination``."""

from typing_extensions import TypedDict


class IssueDestination(TypedDict, closed=True):
    integration_id: "str"
    """<p>The integration identifier for the issue-tracker provider.</p>"""
    project_key: "str"
    """<p>The identifier of the project the issues are filed under.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IssueDestination) -> dict:
    out: dict = {}
    out["integrationId"] = value["integration_id"]
    out["projectKey"] = value["project_key"]
    return out
