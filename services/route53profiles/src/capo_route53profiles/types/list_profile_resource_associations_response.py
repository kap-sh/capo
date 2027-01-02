"""Generated from Smithy shape ``com.amazonaws.route53profiles#ListProfileResourceAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53profiles.types.next_token
    import capo_route53profiles.types.profile_resource_associations


class ListProfileResourceAssociationsResponse(TypedDict, closed=True):
    profile_resource_associations: NotRequired[
        "capo_route53profiles.types.profile_resource_associations.ProfileResourceAssociations"
    ]
    """<p> Information about the profile resource association that you specified in a <code>GetProfileResourceAssociation</code> request. </p>"""
    next_token: NotRequired["capo_route53profiles.types.next_token.NextToken"]
    """<p> If more than <code>MaxResults</code> resource associations match the specified criteria, you can submit another <code>ListProfileResourceAssociations</code> request to get the next group of results. In the next request, specify the value of <code>NextToken</code> from the previous response. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListProfileResourceAssociationsResponse:
    out: ListProfileResourceAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ProfileResourceAssociations") is not None:
        import capo_route53profiles.types.profile_resource_associations

        out["profile_resource_associations"] = (
            capo_route53profiles.types.profile_resource_associations._deserialize_json(
                data["ProfileResourceAssociations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
