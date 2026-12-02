"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#InvalidResourceIssueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_security_manager.types.invalid_resource_issue

InvalidResourceIssueList: TypeAlias = list[
    "capo_network_security_manager.types.invalid_resource_issue.InvalidResourceIssue"
]


# --- restJson1 ser/de ---
def serialize_json(value: InvalidResourceIssueList) -> list:
    import capo_network_security_manager.types.invalid_resource_issue

    out: list = []
    for item in value:
        out.append(
            capo_network_security_manager.types.invalid_resource_issue.serialize_json(
                item
            )
        )
    return out


def deserialize_json(data: list) -> InvalidResourceIssueList:
    import capo_network_security_manager.types.invalid_resource_issue

    out: InvalidResourceIssueList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_security_manager.types.invalid_resource_issue.deserialize_json(
                item
            )
        )
    return out
