"""Generated from Smithy shape ``com.amazonaws.greengrass#ListBulkDeploymentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string
    import capo_greengrass.types.bulk_deployments


class ListBulkDeploymentsResponse(TypedDict, closed=True):
    bulk_deployments: NotRequired[
        "capo_greengrass.types.bulk_deployments.BulkDeployments"
    ]
    """A list of bulk deployments."""
    next_token: NotRequired["capo_greengrass.types.__string.__string"]
    """The token for the next set of results, or ''null'' if there are no additional results."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListBulkDeploymentsResponse:
    out: ListBulkDeploymentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("BulkDeployments") is not None:
        import capo_greengrass.types.bulk_deployments

        out["bulk_deployments"] = (
            capo_greengrass.types.bulk_deployments._deserialize_json(
                data["BulkDeployments"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
