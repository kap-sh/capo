"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#ListSignalCatalogsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotfleetwise.types.next_token
    import capo_iotfleetwise.types.signal_catalog_summaries


class ListSignalCatalogsResponse(TypedDict, closed=True):
    summaries: NotRequired[
        "capo_iotfleetwise.types.signal_catalog_summaries.signalCatalogSummaries"
    ]
    """<p> A list of information about each signal catalog. </p>"""
    next_token: NotRequired["capo_iotfleetwise.types.next_token.nextToken"]
    """<p> The token to retrieve the next set of results, or <code>null</code> if there are no more results. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListSignalCatalogsResponse:
    out: ListSignalCatalogsResponse = {}  # type: ignore[typeddict-item]
    if data.get("summaries") is not None:
        import capo_iotfleetwise.types.signal_catalog_summaries

        out["summaries"] = (
            capo_iotfleetwise.types.signal_catalog_summaries._deserialize_aws_json_1_0(
                data["summaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
