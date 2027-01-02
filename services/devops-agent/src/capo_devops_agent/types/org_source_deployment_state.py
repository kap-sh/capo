"""Generated from Smithy shape ``com.amazonaws.devopsagent#OrgSourceDeploymentState``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_devops_agent.types.org_source_issue_list


class OrgSourceDeploymentState(TypedDict, closed=True):
    deployed_account_count: NotRequired["int"]
    """<p>The number of accounts in the targeted Amazon Web Services Organization or organizational unit that have successfully been deployed to.</p>"""
    issues: NotRequired[
        "capo_devops_agent.types.org_source_issue_list.OrgSourceIssueList"
    ]
    """<p>The issues encountered while deploying the source configuration across the accounts in the Amazon Web Services Organization.</p>"""
    last_evaluated_at: NotRequired["datetime.datetime"]
    """<p>The timestamp of the most recent evaluation of the organization-wide deployment state.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OrgSourceDeploymentState) -> dict:
    out: dict = {}
    if "deployed_account_count" in value:
        out["deployedAccountCount"] = value["deployed_account_count"]
    if "issues" in value:
        import capo_devops_agent.types.org_source_issue_list

        out["issues"] = capo_devops_agent.types.org_source_issue_list._serialize_json(
            value["issues"]
        )
    if "last_evaluated_at" in value:
        import capo_devops_agent._protocol.serialize

        out["lastEvaluatedAt"] = capo_devops_agent._protocol.serialize.fmt_date_time(
            value["last_evaluated_at"]
        )
    return out


def _deserialize_json(data: dict) -> OrgSourceDeploymentState:
    out: OrgSourceDeploymentState = {}  # type: ignore[typeddict-item]
    if data.get("deployedAccountCount") is not None:
        out["deployed_account_count"] = data["deployedAccountCount"]
    if data.get("issues") is not None:
        import capo_devops_agent.types.org_source_issue_list

        out["issues"] = capo_devops_agent.types.org_source_issue_list._deserialize_json(
            data["issues"]
        )
    if data.get("lastEvaluatedAt") is not None:
        import datetime

        out["last_evaluated_at"] = datetime.datetime.fromisoformat(
            data["lastEvaluatedAt"].replace("Z", "+00:00")
        )
    return out


def _redact_sensitive(value: OrgSourceDeploymentState) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "issues" in value:
        import capo_devops_agent.types.org_source_issue_list

        out["issues"] = capo_devops_agent.types.org_source_issue_list._redact_sensitive(
            value["issues"]
        )
    return out
