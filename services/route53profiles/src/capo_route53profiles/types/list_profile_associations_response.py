"""Generated from Smithy shape ``com.amazonaws.route53profiles#ListProfileAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53profiles.types.next_token
    import capo_route53profiles.types.profile_associations


class ListProfileAssociationsResponse(TypedDict, closed=True):
    profile_associations: NotRequired[
        "capo_route53profiles.types.profile_associations.ProfileAssociations"
    ]
    """<p> A complex type that containts settings information about the profile's VPC associations. </p>"""
    next_token: NotRequired["capo_route53profiles.types.next_token.NextToken"]
    """<p> If more than <code>MaxResults</code> profile associations match the specified criteria, you can submit another <code>ListProfileAssociations</code> request to get the next group of results. In the next request, specify the value of <code>NextToken</code> from the previous response. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListProfileAssociationsResponse:
    out: ListProfileAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ProfileAssociations") is not None:
        import capo_route53profiles.types.profile_associations

        out["profile_associations"] = (
            capo_route53profiles.types.profile_associations._deserialize_json(
                data["ProfileAssociations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
