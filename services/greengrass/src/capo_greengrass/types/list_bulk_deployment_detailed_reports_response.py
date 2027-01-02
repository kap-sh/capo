"""Generated from Smithy shape ``com.amazonaws.greengrass#ListBulkDeploymentDetailedReportsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string
    import capo_greengrass.types.bulk_deployment_results


class ListBulkDeploymentDetailedReportsResponse(TypedDict, closed=True):
    deployments: NotRequired[
        "capo_greengrass.types.bulk_deployment_results.BulkDeploymentResults"
    ]
    """A list of the individual group deployments in the bulk deployment operation."""
    next_token: NotRequired["capo_greengrass.types.__string.__string"]
    """The token for the next set of results, or ''null'' if there are no additional results."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListBulkDeploymentDetailedReportsResponse:
    out: ListBulkDeploymentDetailedReportsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Deployments") is not None:
        import capo_greengrass.types.bulk_deployment_results

        out["deployments"] = (
            capo_greengrass.types.bulk_deployment_results._deserialize_json(
                data["Deployments"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
