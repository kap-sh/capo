"""Generated from Smithy shape ``com.amazonaws.identitystore#IsMemberInGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_identitystore.types.group_membership_existence_results


class IsMemberInGroupsResponse(TypedDict, closed=True):
    results: "capo_identitystore.types.group_membership_existence_results.GroupMembershipExistenceResults"
    """<p>A list containing the results of membership existence checks.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> IsMemberInGroupsResponse:
    out: IsMemberInGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Results") is not None:
        import capo_identitystore.types.group_membership_existence_results

        out["results"] = (
            capo_identitystore.types.group_membership_existence_results._deserialize_aws_json_1_1(
                data["Results"]
            )
        )
    else:
        out["results"] = []
    return out
