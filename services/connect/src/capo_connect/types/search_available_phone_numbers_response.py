"""Generated from Smithy shape ``com.amazonaws.connect#SearchAvailablePhoneNumbersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.available_numbers_list
    import capo_connect.types.large_next_token


class SearchAvailablePhoneNumbersResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_connect.types.large_next_token.LargeNextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""
    available_numbers_list: NotRequired[
        "capo_connect.types.available_numbers_list.AvailableNumbersList"
    ]
    """<p>A list of available phone numbers that you can claim to your Connect Customer instance or traffic distribution group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchAvailablePhoneNumbersResponse:
    out: SearchAvailablePhoneNumbersResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("AvailableNumbersList") is not None:
        import capo_connect.types.available_numbers_list

        out["available_numbers_list"] = (
            capo_connect.types.available_numbers_list._deserialize_json(
                data["AvailableNumbersList"]
            )
        )
    return out
