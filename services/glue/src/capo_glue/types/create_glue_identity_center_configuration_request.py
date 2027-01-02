"""Generated from Smithy shape ``com.amazonaws.glue#CreateGlueIdentityCenterConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.identity_center_instance_arn
    import capo_glue.types.identity_center_scopes_list
    import capo_glue.types.nullable_boolean


class CreateGlueIdentityCenterConfigurationRequest(TypedDict, closed=True):
    instance_arn: (
        "capo_glue.types.identity_center_instance_arn.IdentityCenterInstanceArn"
    )
    """<p>The Amazon Resource Name (ARN) of the Identity Center instance to be associated with the Glue configuration.</p>"""
    scopes: NotRequired[
        "capo_glue.types.identity_center_scopes_list.IdentityCenterScopesList"
    ]
    """<p>A list of Identity Center scopes that define the permissions and access levels for the Glue configuration.</p>"""
    user_background_sessions_enabled: NotRequired[
        "capo_glue.types.nullable_boolean.NullableBoolean"
    ]
    """<p>Specifies whether users can run background sessions when using Identity Center authentication with Glue services.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: CreateGlueIdentityCenterConfigurationRequest,
) -> dict:
    out: dict = {}
    out["InstanceArn"] = value["instance_arn"]
    if "scopes" in value:
        import capo_glue.types.identity_center_scopes_list

        out["Scopes"] = (
            capo_glue.types.identity_center_scopes_list._serialize_aws_json_1_1(
                value["scopes"]
            )
        )
    if "user_background_sessions_enabled" in value:
        out["UserBackgroundSessionsEnabled"] = value["user_background_sessions_enabled"]
    return out
