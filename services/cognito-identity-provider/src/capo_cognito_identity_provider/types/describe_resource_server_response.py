"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#DescribeResourceServerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cognito_identity_provider.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.resource_server_type


class DescribeResourceServerResponse(TypedDict, closed=True):
    resource_server: (
        "capo_cognito_identity_provider.types.resource_server_type.ResourceServerType"
    )
    """<p>The details of the requested resource server.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeResourceServerResponse:
    out: DescribeResourceServerResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceServer") is not None:
        import capo_cognito_identity_provider.types.resource_server_type

        out["resource_server"] = (
            capo_cognito_identity_provider.types.resource_server_type._deserialize_aws_json_1_1(
                data["ResourceServer"]
            )
        )
    else:
        raise DeserializationError(
            "DescribeResourceServerResponse.resource_server required"
        )
    return out
