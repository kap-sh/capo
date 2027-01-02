"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#GetDomainForOrganizationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.domain_id


class GetDomainForOrganizationInput(TypedDict, closed=True):
    domain_id: "capo_cloudwatchomni.types.domain_id.DomainId"
    """The ID of the organization domain."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetDomainForOrganizationInput) -> dict:
    out: dict = {}
    out["domainId"] = value["domain_id"]
    return out
