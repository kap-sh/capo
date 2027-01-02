"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#ListRotationOverridesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_contacts.types.pagination_token
    import capo_ssm_contacts.types.rotation_overrides


class ListRotationOverridesResult(TypedDict, closed=True):
    rotation_overrides: NotRequired[
        "capo_ssm_contacts.types.rotation_overrides.RotationOverrides"
    ]
    """<p>A list of rotation overrides in the specified time range.</p>"""
    next_token: NotRequired["capo_ssm_contacts.types.pagination_token.PaginationToken"]
    """<p>The token for the next set of items to return. Use this token to get the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListRotationOverridesResult:
    out: ListRotationOverridesResult = {}  # type: ignore[typeddict-item]
    if data.get("RotationOverrides") is not None:
        import capo_ssm_contacts.types.rotation_overrides

        out["rotation_overrides"] = (
            capo_ssm_contacts.types.rotation_overrides._deserialize_aws_json_1_1(
                data["RotationOverrides"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
