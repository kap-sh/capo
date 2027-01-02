"""Generated from Smithy shape ``com.amazonaws.configservice#ListResourceEvaluationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.resource_evaluations
    import capo_config_service.types.string


class ListResourceEvaluationsResponse(TypedDict, closed=True):
    resource_evaluations: NotRequired[
        "capo_config_service.types.resource_evaluations.ResourceEvaluations"
    ]
    """<p>Returns a <code>ResourceEvaluations</code> object.</p>"""
    next_token: NotRequired["capo_config_service.types.string.String"]
    """<p>The <code>nextToken</code> string returned on a previous page that you use to get the next page of results in a paginated response.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListResourceEvaluationsResponse:
    out: ListResourceEvaluationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceEvaluations") is not None:
        import capo_config_service.types.resource_evaluations

        out["resource_evaluations"] = (
            capo_config_service.types.resource_evaluations._deserialize_aws_json_1_1(
                data["ResourceEvaluations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
