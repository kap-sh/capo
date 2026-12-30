"""Generated from Smithy shape ``com.amazonaws.sns#OptInPhoneNumberResponse``."""

from typing_extensions import TypedDict

from capo_sns._protocol.xml import Element


class OptInPhoneNumberResponse(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> OptInPhoneNumberResponse:
    out: OptInPhoneNumberResponse = {}  # type: ignore[typeddict-item]
    return out
