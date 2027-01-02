"""Generated from Smithy shape ``com.amazonaws.devopsagent#OrgSourceIssue``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.account_id_list
    import capo_devops_agent.types.org_source_account_reason_code
    import capo_devops_agent.types.org_source_issue_message


class OrgSourceIssue(TypedDict, closed=True):
    reason_code: "capo_devops_agent.types.org_source_account_reason_code.OrgSourceAccountReasonCode"
    """<p>A code that identifies the reason for the issue.</p>"""
    account_count: "int"
    """<p>The number of accounts affected by this issue.</p>"""
    account_ids: "capo_devops_agent.types.account_id_list.AccountIdList"
    """<p>The Amazon Web Services account IDs affected by this issue.</p>"""
    message: NotRequired[
        "capo_devops_agent.types.org_source_issue_message.OrgSourceIssueMessage"
    ]
    """<p>A description of the issue.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OrgSourceIssue) -> dict:
    out: dict = {}
    import capo_devops_agent.types.org_source_account_reason_code

    out["reasonCode"] = (
        capo_devops_agent.types.org_source_account_reason_code._serialize_json(
            value["reason_code"]
        )
    )
    out["accountCount"] = value["account_count"]
    import capo_devops_agent.types.account_id_list

    out["accountIds"] = capo_devops_agent.types.account_id_list._serialize_json(
        value["account_ids"]
    )
    if "message" in value:
        out["message"] = value["message"]
    return out


def _deserialize_json(data: dict) -> OrgSourceIssue:
    out: OrgSourceIssue = {}  # type: ignore[typeddict-item]
    if data.get("reasonCode") is not None:
        import capo_devops_agent.types.org_source_account_reason_code

        out["reason_code"] = (
            capo_devops_agent.types.org_source_account_reason_code._deserialize_json(
                data["reasonCode"]
            )
        )
    else:
        import typing

        out["reason_code"] = typing.cast(
            "capo_devops_agent.types.org_source_account_reason_code.OrgSourceAccountReasonCode",
            "",
        )
    if data.get("accountCount") is not None:
        out["account_count"] = data["accountCount"]
    else:
        out["account_count"] = 0
    if data.get("accountIds") is not None:
        import capo_devops_agent.types.account_id_list

        out["account_ids"] = capo_devops_agent.types.account_id_list._deserialize_json(
            data["accountIds"]
        )
    else:
        out["account_ids"] = []
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


def _redact_sensitive(value: OrgSourceIssue) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "message" in value:
        out["message"] = "*** Sensitive Data Redacted ***"
    return out
