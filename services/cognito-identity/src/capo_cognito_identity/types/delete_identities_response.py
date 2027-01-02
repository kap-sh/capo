"""Generated from Smithy shape ``com.amazonaws.cognitoidentity#DeleteIdentitiesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity.types.unprocessed_identity_id_list


class DeleteIdentitiesResponse(TypedDict, closed=True):
    unprocessed_identity_ids: NotRequired[
        "capo_cognito_identity.types.unprocessed_identity_id_list.UnprocessedIdentityIdList"
    ]
    """<p>An array of UnprocessedIdentityId objects, each of which contains an ErrorCode and IdentityId.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteIdentitiesResponse:
    out: DeleteIdentitiesResponse = {}  # type: ignore[typeddict-item]
    if data.get("UnprocessedIdentityIds") is not None:
        import capo_cognito_identity.types.unprocessed_identity_id_list

        out["unprocessed_identity_ids"] = (
            capo_cognito_identity.types.unprocessed_identity_id_list._deserialize_aws_json_1_1(
                data["UnprocessedIdentityIds"]
            )
        )
    return out
