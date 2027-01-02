"""Generated from Smithy shape ``com.amazonaws.ses#SetIdentityFeedbackForwardingEnabledResponse``."""

from typing_extensions import TypedDict

from capo_ses._protocol.xml import Element


class SetIdentityFeedbackForwardingEnabledResponse(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> SetIdentityFeedbackForwardingEnabledResponse:
    out: SetIdentityFeedbackForwardingEnabledResponse = {}  # type: ignore[typeddict-item]
    return out
