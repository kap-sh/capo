"""Generated from Smithy shape ``com.amazonaws.ssoadmin#GetApplicationGrantRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.application_arn
    import capo_sso_admin.types.grant_type


class GetApplicationGrantRequest(TypedDict, closed=True):
    application_arn: "capo_sso_admin.types.application_arn.ApplicationArn"
    """<p>Specifies the ARN of the application that contains the grant.</p>"""
    grant_type: "capo_sso_admin.types.grant_type.GrantType"
    """<p>Specifies the type of grant.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetApplicationGrantRequest) -> dict:
    out: dict = {}
    out["ApplicationArn"] = value["application_arn"]
    import capo_sso_admin.types.grant_type

    out["GrantType"] = capo_sso_admin.types.grant_type._serialize_aws_json_1_1(
        value["grant_type"]
    )
    return out
