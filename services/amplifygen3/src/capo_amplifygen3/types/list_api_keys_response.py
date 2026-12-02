"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ListApiKeysResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.api_key_summary_list
    import capo_amplifygen3.types.next_token


class ListApiKeysResponse(TypedDict, closed=True):
    api_keys: "capo_amplifygen3.types.api_key_summary_list.ApiKeySummaryList"
    """<p>The API keys for the branch. Each item includes the key's metadata, not its value.</p>"""
    next_token: NotRequired["capo_amplifygen3.types.next_token.NextToken"]
    """<p>The pagination token to use to retrieve the next page of results. This value is null when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListApiKeysResponse) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.api_key_summary_list

    out["ApiKeys"] = capo_amplifygen3.types.api_key_summary_list.serialize_json(
        value["api_keys"]
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListApiKeysResponse:
    out: ListApiKeysResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApiKeys") is not None:
        import capo_amplifygen3.types.api_key_summary_list

        out["api_keys"] = capo_amplifygen3.types.api_key_summary_list.deserialize_json(
            data["ApiKeys"]
        )
    else:
        out["api_keys"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
