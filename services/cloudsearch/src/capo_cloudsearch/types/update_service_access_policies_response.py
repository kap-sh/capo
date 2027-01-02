"""Generated from Smithy shape ``com.amazonaws.cloudsearch#UpdateServiceAccessPoliciesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudsearch._protocol.xml import Element
from capo_cloudsearch.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cloudsearch.types.access_policies_status


class UpdateServiceAccessPoliciesResponse(TypedDict, closed=True):
    access_policies: (
        "capo_cloudsearch.types.access_policies_status.AccessPoliciesStatus"
    )
    """<p>The access rules configured for the domain.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> UpdateServiceAccessPoliciesResponse:
    out: UpdateServiceAccessPoliciesResponse = {}  # type: ignore[typeddict-item]
    child_access_policies = el.find("AccessPolicies")
    if child_access_policies is not None:
        import capo_cloudsearch.types.access_policies_status

        out["access_policies"] = (
            capo_cloudsearch.types.access_policies_status._deserialize_query(
                child_access_policies
            )
        )
    else:
        raise DeserializationError(
            "UpdateServiceAccessPoliciesResponse.access_policies required"
        )
    return out
