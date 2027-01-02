"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#OpportunityEngagementInvitationSortName``."""

from typing import Literal, TypeAlias

"""<p>The name of the field that sorts a list of engagement invitations. The only valid value is <code>InvitationDate</code>.</p>"""
OpportunityEngagementInvitationSortName: TypeAlias = Literal["InvitationDate",]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: OpportunityEngagementInvitationSortName) -> str:
    return value
