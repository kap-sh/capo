"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ListObservationsOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.observation_list
    import capo_cloudwatchomni.types.pagination_token


class ListObservationsOutput(TypedDict, closed=True):
    items: "capo_cloudwatchomni.types.observation_list.ObservationList"
    """The observations matching the request, most recently updated first."""
    next_token: NotRequired[
        "capo_cloudwatchomni.types.pagination_token.PaginationToken"
    ]
    """Pagination token for the next page; absent when there are no more results."""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListObservationsOutput:
    out: ListObservationsOutput = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_cloudwatchomni.types.observation_list

        out["items"] = capo_cloudwatchomni.types.observation_list._deserialize_cbor(
            data["items"]
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def _redact_sensitive(value: ListObservationsOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "items" in value:
        import capo_cloudwatchomni.types.observation_list

        out["items"] = capo_cloudwatchomni.types.observation_list._redact_sensitive(
            value["items"]
        )
    return out
