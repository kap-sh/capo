"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#HttpAuthentication``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_cloudwatch_logs.errors import DeserializationError, SerializationError
from capo_cloudwatch_logs.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.api_key_authentication
    import capo_cloudwatch_logs.types.bearer_token_authentication
    import capo_cloudwatch_logs.types.http_basic_authentication


class HttpAuthenticationApiKeyMember(TypedDict, closed=True):
    apiKey: "capo_cloudwatch_logs.types.api_key_authentication.ApiKeyAuthentication"


class HttpAuthenticationBearerTokenMember(TypedDict, closed=True):
    bearerToken: "capo_cloudwatch_logs.types.bearer_token_authentication.BearerTokenAuthentication"


class HttpAuthenticationHttpBasicMember(TypedDict, closed=True):
    httpBasic: (
        "capo_cloudwatch_logs.types.http_basic_authentication.HttpBasicAuthentication"
    )


HttpAuthentication: TypeAlias = (
    HttpAuthenticationApiKeyMember
    | HttpAuthenticationBearerTokenMember
    | HttpAuthenticationHttpBasicMember
    | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HttpAuthentication) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"HttpAuthentication: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "apiKey" in value:
        import capo_cloudwatch_logs.types.api_key_authentication

        return {
            "apiKey": capo_cloudwatch_logs.types.api_key_authentication._serialize_aws_json_1_1(
                value["apiKey"]
            )
        }
    elif "bearerToken" in value:
        import capo_cloudwatch_logs.types.bearer_token_authentication

        return {
            "bearerToken": capo_cloudwatch_logs.types.bearer_token_authentication._serialize_aws_json_1_1(
                value["bearerToken"]
            )
        }
    elif "httpBasic" in value:
        import capo_cloudwatch_logs.types.http_basic_authentication

        return {
            "httpBasic": capo_cloudwatch_logs.types.http_basic_authentication._serialize_aws_json_1_1(
                value["httpBasic"]
            )
        }
    else:
        raise SerializationError("HttpAuthentication: no variant present")


def _deserialize_aws_json_1_1(data: dict) -> HttpAuthentication:
    if data.get("apiKey") is not None:
        import capo_cloudwatch_logs.types.api_key_authentication

        return {
            "apiKey": capo_cloudwatch_logs.types.api_key_authentication._deserialize_aws_json_1_1(
                data["apiKey"]
            )
        }
    elif data.get("bearerToken") is not None:
        import capo_cloudwatch_logs.types.bearer_token_authentication

        return {
            "bearerToken": capo_cloudwatch_logs.types.bearer_token_authentication._deserialize_aws_json_1_1(
                data["bearerToken"]
            )
        }
    elif data.get("httpBasic") is not None:
        import capo_cloudwatch_logs.types.http_basic_authentication

        return {
            "httpBasic": capo_cloudwatch_logs.types.http_basic_authentication._deserialize_aws_json_1_1(
                data["httpBasic"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("HttpAuthentication: no recognized variant key")
