"""Generated from Smithy shape ``com.amazonaws.ses#PutIdentityPolicyResponse``."""

from typing_extensions import TypedDict

from capo_ses._protocol.xml import Element


class PutIdentityPolicyResponse(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> PutIdentityPolicyResponse:
    out: PutIdentityPolicyResponse = {}  # type: ignore[typeddict-item]
    return out
