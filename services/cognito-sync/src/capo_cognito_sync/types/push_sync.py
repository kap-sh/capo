"""Generated from Smithy shape ``com.amazonaws.cognitosync#PushSync``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_sync.types.application_arn_list
    import capo_cognito_sync.types.assume_role_arn


class PushSync(TypedDict, closed=True):
    application_arns: NotRequired[
        "capo_cognito_sync.types.application_arn_list.ApplicationArnList"
    ]
    """<p>List of SNS platform application ARNs that could be used by clients.</p>"""
    role_arn: NotRequired["capo_cognito_sync.types.assume_role_arn.AssumeRoleArn"]
    """<p>A role configured to allow Cognito to call SNS on behalf of the developer.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PushSync) -> dict:
    out: dict = {}
    if "application_arns" in value:
        import capo_cognito_sync.types.application_arn_list

        out["ApplicationArns"] = (
            capo_cognito_sync.types.application_arn_list._serialize_json(
                value["application_arns"]
            )
        )
    if "role_arn" in value:
        out["RoleArn"] = value["role_arn"]
    return out


def _deserialize_json(data: dict) -> PushSync:
    out: PushSync = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationArns") is not None:
        import capo_cognito_sync.types.application_arn_list

        out["application_arns"] = (
            capo_cognito_sync.types.application_arn_list._deserialize_json(
                data["ApplicationArns"]
            )
        )
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    return out
