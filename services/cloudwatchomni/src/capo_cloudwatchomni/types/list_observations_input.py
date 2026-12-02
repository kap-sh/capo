"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ListObservationsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.observation_filters
    import capo_cloudwatchomni.types.observation_id_list
    import capo_cloudwatchomni.types.pagination_token


class ListObservationsInput(TypedDict, closed=True):
    filters: NotRequired[
        "capo_cloudwatchomni.types.observation_filters.ObservationFilters"
    ]
    """Criteria restricting which observations are returned."""
    max_results: NotRequired["int"]
    """The maximum number of observations to return in a single page. Valid range is 1 to 100. When omitted, the service defaults to 50."""
    next_token: NotRequired[
        "capo_cloudwatchomni.types.pagination_token.PaginationToken"
    ]
    """Pagination token from a previous response, to retrieve the next page."""
    observation_ids: NotRequired[
        "capo_cloudwatchomni.types.observation_id_list.ObservationIdList"
    ]
    """Optional batch-get filter. When set, observations are fetched by ID under the caller's account. Pagination still applies: maxResults bounds the returned observations per page; nextToken cursors through the input ID list. An ID that does not exist, or that the caller is not permitted to read, is omitted from items; compare the IDs you requested against the IDs returned across all pages to find them. observationIds is mutually exclusive with filters: passing filters alongside observationIds returns a ValidationException. Use a follow-up ListObservations call without observationIds for filtered queries."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListObservationsInput) -> dict:
    out: dict = {}
    if "filters" in value:
        import capo_cloudwatchomni.types.observation_filters

        out["filters"] = capo_cloudwatchomni.types.observation_filters.serialize_cbor(
            value["filters"]
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "observation_ids" in value:
        import capo_cloudwatchomni.types.observation_id_list

        out["observationIds"] = (
            capo_cloudwatchomni.types.observation_id_list.serialize_cbor(
                value["observation_ids"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> ListObservationsInput:
    out: ListObservationsInput = {}  # type: ignore[typeddict-item]
    if data.get("filters") is not None:
        import capo_cloudwatchomni.types.observation_filters

        out["filters"] = capo_cloudwatchomni.types.observation_filters.deserialize_cbor(
            data["filters"]
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("observationIds") is not None:
        import capo_cloudwatchomni.types.observation_id_list

        out["observation_ids"] = (
            capo_cloudwatchomni.types.observation_id_list.deserialize_cbor(
                data["observationIds"]
            )
        )
    return out
