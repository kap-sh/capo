"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ListDistributionConfigurationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.distribution_configuration_summary_list
    import capo_imagebuilder.types.non_empty_string
    import capo_imagebuilder.types.pagination_token


class ListDistributionConfigurationsResponse(TypedDict, closed=True):
    request_id: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The request ID that uniquely identifies this request.</p>"""
    distribution_configuration_summary_list: NotRequired[
        "capo_imagebuilder.types.distribution_configuration_summary_list.DistributionConfigurationSummaryList"
    ]
    """<p>The list of distributions.</p>"""
    next_token: NotRequired["capo_imagebuilder.types.pagination_token.PaginationToken"]
    """<p>The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDistributionConfigurationsResponse:
    out: ListDistributionConfigurationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("requestId") is not None:
        out["request_id"] = data["requestId"]
    if data.get("distributionConfigurationSummaryList") is not None:
        import capo_imagebuilder.types.distribution_configuration_summary_list

        out["distribution_configuration_summary_list"] = (
            capo_imagebuilder.types.distribution_configuration_summary_list._deserialize_json(
                data["distributionConfigurationSummaryList"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
