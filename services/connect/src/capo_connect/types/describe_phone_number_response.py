"""Generated from Smithy shape ``com.amazonaws.connect#DescribePhoneNumberResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.claimed_phone_number_summary


class DescribePhoneNumberResponse(TypedDict, closed=True):
    claimed_phone_number_summary: NotRequired[
        "capo_connect.types.claimed_phone_number_summary.ClaimedPhoneNumberSummary"
    ]
    """<p>Information about a phone number that's been claimed to your Connect Customer instance or traffic distribution group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribePhoneNumberResponse:
    out: DescribePhoneNumberResponse = {}  # type: ignore[typeddict-item]
    if data.get("ClaimedPhoneNumberSummary") is not None:
        import capo_connect.types.claimed_phone_number_summary

        out["claimed_phone_number_summary"] = (
            capo_connect.types.claimed_phone_number_summary._deserialize_json(
                data["ClaimedPhoneNumberSummary"]
            )
        )
    return out
