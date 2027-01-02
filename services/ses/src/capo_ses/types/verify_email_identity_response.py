"""Generated from Smithy shape ``com.amazonaws.ses#VerifyEmailIdentityResponse``."""

from typing_extensions import TypedDict

from capo_ses._protocol.xml import Element


class VerifyEmailIdentityResponse(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> VerifyEmailIdentityResponse:
    out: VerifyEmailIdentityResponse = {}  # type: ignore[typeddict-item]
    return out
