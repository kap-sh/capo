"""Generated from Smithy shape ``com.amazonaws.ses#DeleteIdentityPolicyResponse``."""

from typing_extensions import TypedDict

from capo_ses._protocol.xml import Element


class DeleteIdentityPolicyResponse(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DeleteIdentityPolicyResponse:
    out: DeleteIdentityPolicyResponse = {}  # type: ignore[typeddict-item]
    return out
