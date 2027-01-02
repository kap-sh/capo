"""Generated from Smithy shape ``com.amazonaws.sesv2#GetTenantResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.tenant


class GetTenantResponse(TypedDict, closed=True):
    tenant: NotRequired["capo_sesv2.types.tenant.Tenant"]
    """<p>A structure that contains details about the tenant.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTenantResponse:
    out: GetTenantResponse = {}  # type: ignore[typeddict-item]
    if data.get("Tenant") is not None:
        import capo_sesv2.types.tenant

        out["tenant"] = capo_sesv2.types.tenant._deserialize_json(data["Tenant"])
    return out
