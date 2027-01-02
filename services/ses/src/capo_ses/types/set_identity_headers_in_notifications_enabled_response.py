"""Generated from Smithy shape ``com.amazonaws.ses#SetIdentityHeadersInNotificationsEnabledResponse``."""

from typing_extensions import TypedDict

from capo_ses._protocol.xml import Element


class SetIdentityHeadersInNotificationsEnabledResponse(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> SetIdentityHeadersInNotificationsEnabledResponse:
    out: SetIdentityHeadersInNotificationsEnabledResponse = {}  # type: ignore[typeddict-item]
    return out
