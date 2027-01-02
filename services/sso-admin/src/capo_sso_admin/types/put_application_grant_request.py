"""Generated from Smithy shape ``com.amazonaws.ssoadmin#PutApplicationGrantRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.application_arn
    import capo_sso_admin.types.grant
    import capo_sso_admin.types.grant_type


class PutApplicationGrantRequest(TypedDict, closed=True):
    application_arn: "capo_sso_admin.types.application_arn.ApplicationArn"
    """<p>Specifies the ARN of the application to update.</p>"""
    grant_type: "capo_sso_admin.types.grant_type.GrantType"
    """<p>Specifies the type of grant to update.</p>"""
    grant: "capo_sso_admin.types.grant.Grant"
    """<p>Specifies a structure that describes the grant to update.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PutApplicationGrantRequest) -> dict:
    out: dict = {}
    out["ApplicationArn"] = value["application_arn"]
    import capo_sso_admin.types.grant_type

    out["GrantType"] = capo_sso_admin.types.grant_type._serialize_aws_json_1_1(
        value["grant_type"]
    )
    import capo_sso_admin.types.grant

    out["Grant"] = capo_sso_admin.types.grant._serialize_aws_json_1_1(value["grant"])
    return out
