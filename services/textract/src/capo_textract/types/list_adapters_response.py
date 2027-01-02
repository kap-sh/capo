"""Generated from Smithy shape ``com.amazonaws.textract#ListAdaptersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.adapter_list
    import capo_textract.types.pagination_token


class ListAdaptersResponse(TypedDict, closed=True):
    adapters: NotRequired["capo_textract.types.adapter_list.AdapterList"]
    """<p>A list of adapters that matches the filtering criteria specified when calling ListAdapters.</p>"""
    next_token: NotRequired["capo_textract.types.pagination_token.PaginationToken"]
    """<p>Identifies the next page of results to return when listing adapters.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListAdaptersResponse:
    out: ListAdaptersResponse = {}  # type: ignore[typeddict-item]
    if data.get("Adapters") is not None:
        import capo_textract.types.adapter_list

        out["adapters"] = capo_textract.types.adapter_list._deserialize_aws_json_1_1(
            data["Adapters"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListAdaptersResponse:
    out: ListAdaptersResponse = {}  # type: ignore[typeddict-item]
    if data.get("Adapters") is not None:
        import capo_textract.types.adapter_list

        out["adapters"] = capo_textract.types.adapter_list._deserialize_cbor(
            data["Adapters"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
