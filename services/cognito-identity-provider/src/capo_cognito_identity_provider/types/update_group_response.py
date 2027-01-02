"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#UpdateGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.group_type


class UpdateGroupResponse(TypedDict, closed=True):
    group: NotRequired["capo_cognito_identity_provider.types.group_type.GroupType"]
    """<p>Contains the updated details of the group, including precedence, IAM role, and description.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateGroupResponse:
    out: UpdateGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("Group") is not None:
        import capo_cognito_identity_provider.types.group_type

        out["group"] = (
            capo_cognito_identity_provider.types.group_type._deserialize_aws_json_1_1(
                data["Group"]
            )
        )
    return out
