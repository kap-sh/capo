"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#GetGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.group_type


class GetGroupResponse(TypedDict, closed=True):
    group: NotRequired["capo_cognito_identity_provider.types.group_type.GroupType"]
    """<p>A container for the requested group. Includes description, precedence, and IAM role values.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetGroupResponse:
    out: GetGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("Group") is not None:
        import capo_cognito_identity_provider.types.group_type

        out["group"] = (
            capo_cognito_identity_provider.types.group_type._deserialize_aws_json_1_1(
                data["Group"]
            )
        )
    return out
