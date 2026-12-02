"""Generated from Smithy shape ``com.amazonaws.assurance#SharePointConnectionKey``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.entra_tenant_id


class SharePointConnectionKey(TypedDict, closed=True):
    tenant_id: "capo_assurance.types.entra_tenant_id.EntraTenantId"
    """<p>The ID of the Microsoft Entra tenant. This is the <code>sharepoint.tenantId</code> value in <code>ListEnvironmentConnections</code>.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SharePointConnectionKey) -> dict:
    out: dict = {}
    out["tenantId"] = value["tenant_id"]
    return out


def deserialize_cbor(data: dict) -> SharePointConnectionKey:
    out: SharePointConnectionKey = {}  # type: ignore[typeddict-item]
    if data.get("tenantId") is not None:
        out["tenant_id"] = data["tenantId"]
    else:
        out["tenant_id"] = ""
    return out
