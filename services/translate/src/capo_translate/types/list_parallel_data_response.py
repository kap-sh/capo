"""Generated from Smithy shape ``com.amazonaws.translate#ListParallelDataResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_translate.types.next_token
    import capo_translate.types.parallel_data_properties_list


class ListParallelDataResponse(TypedDict, closed=True):
    parallel_data_properties_list: NotRequired[
        "capo_translate.types.parallel_data_properties_list.ParallelDataPropertiesList"
    ]
    """<p>The properties of the parallel data resources returned by this request.</p>"""
    next_token: NotRequired["capo_translate.types.next_token.NextToken"]
    """<p>The string to use in a subsequent request to get the next page of results in a paginated response. This value is null if there are no additional pages.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListParallelDataResponse:
    out: ListParallelDataResponse = {}  # type: ignore[typeddict-item]
    if data.get("ParallelDataPropertiesList") is not None:
        import capo_translate.types.parallel_data_properties_list

        out["parallel_data_properties_list"] = (
            capo_translate.types.parallel_data_properties_list._deserialize_aws_json_1_1(
                data["ParallelDataPropertiesList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListParallelDataResponse:
    out: ListParallelDataResponse = {}  # type: ignore[typeddict-item]
    if data.get("ParallelDataPropertiesList") is not None:
        import capo_translate.types.parallel_data_properties_list

        out["parallel_data_properties_list"] = (
            capo_translate.types.parallel_data_properties_list._deserialize_cbor(
                data["ParallelDataPropertiesList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
