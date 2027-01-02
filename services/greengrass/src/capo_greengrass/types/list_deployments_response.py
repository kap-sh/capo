"""Generated from Smithy shape ``com.amazonaws.greengrass#ListDeploymentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string
    import capo_greengrass.types.deployments


class ListDeploymentsResponse(TypedDict, closed=True):
    deployments: NotRequired["capo_greengrass.types.deployments.Deployments"]
    """A list of deployments for the requested groups."""
    next_token: NotRequired["capo_greengrass.types.__string.__string"]
    """The token for the next set of results, or ''null'' if there are no additional results."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDeploymentsResponse:
    out: ListDeploymentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Deployments") is not None:
        import capo_greengrass.types.deployments

        out["deployments"] = capo_greengrass.types.deployments._deserialize_json(
            data["Deployments"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
