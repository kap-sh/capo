"""Generated from Smithy shape ``com.amazonaws.efs#DescribeAccountPreferencesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_efs.types.resource_id_preference
    import capo_efs.types.token


class DescribeAccountPreferencesResponse(TypedDict, closed=True):
    resource_id_preference: NotRequired[
        "capo_efs.types.resource_id_preference.ResourceIdPreference"
    ]
    """<p>Describes the resource ID preference setting for the Amazon Web Services account associated with the user making the request, in the current Amazon Web Services Region.</p>"""
    next_token: NotRequired["capo_efs.types.token.Token"]
    """<p>Present if there are more records than returned in the response. You can use the <code>NextToken</code> in the subsequent request to fetch the additional descriptions.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeAccountPreferencesResponse:
    out: DescribeAccountPreferencesResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceIdPreference") is not None:
        import capo_efs.types.resource_id_preference

        out["resource_id_preference"] = (
            capo_efs.types.resource_id_preference._deserialize_json(
                data["ResourceIdPreference"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
