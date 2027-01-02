"""Generated from Smithy shape ``com.amazonaws.connect#ListPhoneNumbersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.next_token
    import capo_connect.types.phone_number_summary_list


class ListPhoneNumbersResponse(TypedDict, closed=True):
    phone_number_summary_list: NotRequired[
        "capo_connect.types.phone_number_summary_list.PhoneNumberSummaryList"
    ]
    """<p>Information about the phone numbers.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPhoneNumbersResponse:
    out: ListPhoneNumbersResponse = {}  # type: ignore[typeddict-item]
    if data.get("PhoneNumberSummaryList") is not None:
        import capo_connect.types.phone_number_summary_list

        out["phone_number_summary_list"] = (
            capo_connect.types.phone_number_summary_list._deserialize_json(
                data["PhoneNumberSummaryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
