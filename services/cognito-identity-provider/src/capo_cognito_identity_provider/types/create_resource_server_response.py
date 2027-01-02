"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#CreateResourceServerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cognito_identity_provider.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.resource_server_type


class CreateResourceServerResponse(TypedDict, closed=True):
    resource_server: (
        "capo_cognito_identity_provider.types.resource_server_type.ResourceServerType"
    )
    """<p>The details of the new resource server.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateResourceServerResponse:
    out: CreateResourceServerResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceServer") is not None:
        import capo_cognito_identity_provider.types.resource_server_type

        out["resource_server"] = (
            capo_cognito_identity_provider.types.resource_server_type._deserialize_aws_json_1_1(
                data["ResourceServer"]
            )
        )
    else:
        raise DeserializationError(
            "CreateResourceServerResponse.resource_server required"
        )
    return out
