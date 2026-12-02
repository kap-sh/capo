"""Generated from Smithy shape ``com.amazonaws.devopsagent#OrgSourceIssueList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_devops_agent.types.org_source_issue

OrgSourceIssueList: TypeAlias = list[
    "capo_devops_agent.types.org_source_issue.OrgSourceIssue"
]


# --- restJson1 ser/de ---
def serialize_json(value: OrgSourceIssueList) -> list:
    import capo_devops_agent.types.org_source_issue

    out: list = []
    for item in value:
        out.append(capo_devops_agent.types.org_source_issue.serialize_json(item))
    return out


def deserialize_json(data: list) -> OrgSourceIssueList:
    import capo_devops_agent.types.org_source_issue

    out: OrgSourceIssueList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_devops_agent.types.org_source_issue.deserialize_json(item))
    return out


def redact_sensitive(value: OrgSourceIssueList) -> list[Any]:
    import capo_devops_agent.types.org_source_issue

    return [
        capo_devops_agent.types.org_source_issue.redact_sensitive(item)
        for item in value
    ]
