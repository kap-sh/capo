"""Generated from Smithy shape ``com.amazonaws.sesv2#GetTenantRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.tenant_name


class GetTenantRequest(TypedDict, closed=True):
    tenant_name: "capo_sesv2.types.tenant_name.TenantName"
    """<p>The name of the tenant to retrieve information about.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetTenantRequest) -> dict:
    out: dict = {}
    out["TenantName"] = value["tenant_name"]
    return out
