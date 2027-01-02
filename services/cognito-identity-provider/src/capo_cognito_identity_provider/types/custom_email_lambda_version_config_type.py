"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#CustomEmailLambdaVersionConfigType``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.arn_type
    import capo_cognito_identity_provider.types.custom_email_sender_lambda_version_type


class CustomEmailLambdaVersionConfigType(TypedDict, closed=True):
    lambda_version: "capo_cognito_identity_provider.types.custom_email_sender_lambda_version_type.CustomEmailSenderLambdaVersionType"
    """<p>The user pool trigger version of the request that Amazon Cognito sends to your Lambda function. Higher-numbered versions add fields that support new features.</p> <p>You must use a <code>LambdaVersion</code> of <code>V1_0</code> with a custom sender function.</p>"""
    lambda_arn: "capo_cognito_identity_provider.types.arn_type.ArnType"
    """<p>The Amazon Resource Name (ARN) of the function that you want to assign to your Lambda trigger.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CustomEmailLambdaVersionConfigType) -> dict:
    out: dict = {}
    import capo_cognito_identity_provider.types.custom_email_sender_lambda_version_type

    out["LambdaVersion"] = (
        capo_cognito_identity_provider.types.custom_email_sender_lambda_version_type._serialize_aws_json_1_1(
            value["lambda_version"]
        )
    )
    out["LambdaArn"] = value["lambda_arn"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> CustomEmailLambdaVersionConfigType:
    out: CustomEmailLambdaVersionConfigType = {}  # type: ignore[typeddict-item]
    if data.get("LambdaVersion") is not None:
        import capo_cognito_identity_provider.types.custom_email_sender_lambda_version_type

        out["lambda_version"] = (
            capo_cognito_identity_provider.types.custom_email_sender_lambda_version_type._deserialize_aws_json_1_1(
                data["LambdaVersion"]
            )
        )
    else:
        import typing

        out["lambda_version"] = typing.cast(
            "capo_cognito_identity_provider.types.custom_email_sender_lambda_version_type.CustomEmailSenderLambdaVersionType",
            "",
        )
    if data.get("LambdaArn") is not None:
        out["lambda_arn"] = data["LambdaArn"]
    else:
        out["lambda_arn"] = ""
    return out
