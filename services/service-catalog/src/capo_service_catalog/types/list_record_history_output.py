"""Generated from Smithy shape ``com.amazonaws.servicecatalog#ListRecordHistoryOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog.types.page_token
    import capo_service_catalog.types.record_details


class ListRecordHistoryOutput(TypedDict, closed=True):
    record_details: NotRequired[
        "capo_service_catalog.types.record_details.RecordDetails"
    ]
    """<p>The records, in reverse chronological order.</p>"""
    next_page_token: NotRequired["capo_service_catalog.types.page_token.PageToken"]
    """<p>The page token to use to retrieve the next set of results. If there are no additional results, this value is null.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListRecordHistoryOutput:
    out: ListRecordHistoryOutput = {}  # type: ignore[typeddict-item]
    if data.get("RecordDetails") is not None:
        import capo_service_catalog.types.record_details

        out["record_details"] = (
            capo_service_catalog.types.record_details._deserialize_aws_json_1_1(
                data["RecordDetails"]
            )
        )
    if data.get("NextPageToken") is not None:
        out["next_page_token"] = data["NextPageToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListRecordHistoryOutput:
    out: ListRecordHistoryOutput = {}  # type: ignore[typeddict-item]
    if data.get("RecordDetails") is not None:
        import capo_service_catalog.types.record_details

        out["record_details"] = (
            capo_service_catalog.types.record_details._deserialize_cbor(
                data["RecordDetails"]
            )
        )
    if data.get("NextPageToken") is not None:
        out["next_page_token"] = data["NextPageToken"]
    return out
