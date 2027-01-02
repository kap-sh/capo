"""Generated from Smithy shape ``com.amazonaws.sns#DeleteSMSSandboxPhoneNumberResult``."""

from typing_extensions import TypedDict

from capo_sns._protocol.xml import Element


class DeleteSMSSandboxPhoneNumberResult(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DeleteSMSSandboxPhoneNumberResult:
    out: DeleteSMSSandboxPhoneNumberResult = {}  # type: ignore[typeddict-item]
    return out
