"""Generated from Smithy shape ``com.amazonaws.workmail#ResetPasswordRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.organization_id
    import capo_workmail.types.password
    import capo_workmail.types.work_mail_identifier


class ResetPasswordRequest(TypedDict, closed=True):
    organization_id: "capo_workmail.types.organization_id.OrganizationId"
    """<p>The identifier of the organization that contains the user for which the password is reset.</p>"""
    user_id: "capo_workmail.types.work_mail_identifier.WorkMailIdentifier"
    """<p>The identifier of the user for whom the password is reset.</p>"""
    password: "capo_workmail.types.password.Password"
    """<p>The new password for the user.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResetPasswordRequest) -> dict:
    out: dict = {}
    out["OrganizationId"] = value["organization_id"]
    out["UserId"] = value["user_id"]
    out["Password"] = value["password"]
    return out


def _redact_sensitive(value: ResetPasswordRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "password" in value:
        out["password"] = "*** Sensitive Data Redacted ***"
    return out
