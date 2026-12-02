"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#IssueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.issue

IssueList: TypeAlias = list["capo_partnercentral_selling.types.issue.Issue"]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: IssueList) -> list:
    import capo_partnercentral_selling.types.issue

    out: list = []
    for item in value:
        out.append(capo_partnercentral_selling.types.issue.serialize_aws_json_1_0(item))
    return out


def deserialize_aws_json_1_0(data: list) -> IssueList:
    import capo_partnercentral_selling.types.issue

    out: IssueList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_selling.types.issue.deserialize_aws_json_1_0(item)
        )
    return out
