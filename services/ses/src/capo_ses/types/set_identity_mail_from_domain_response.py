"""Generated from Smithy shape ``com.amazonaws.ses#SetIdentityMailFromDomainResponse``."""

from typing_extensions import TypedDict

from capo_ses._protocol.xml import Element


class SetIdentityMailFromDomainResponse(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> SetIdentityMailFromDomainResponse:
    out: SetIdentityMailFromDomainResponse = {}  # type: ignore[typeddict-item]
    return out
