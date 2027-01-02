"""Generated from Smithy shape ``com.amazonaws.sesv2#GetDedicatedIpPoolResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.dedicated_ip_pool


class GetDedicatedIpPoolResponse(TypedDict, closed=True):
    dedicated_ip_pool: NotRequired["capo_sesv2.types.dedicated_ip_pool.DedicatedIpPool"]
    """<p>An object that contains information about a dedicated IP pool.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDedicatedIpPoolResponse:
    out: GetDedicatedIpPoolResponse = {}  # type: ignore[typeddict-item]
    if data.get("DedicatedIpPool") is not None:
        import capo_sesv2.types.dedicated_ip_pool

        out["dedicated_ip_pool"] = capo_sesv2.types.dedicated_ip_pool._deserialize_json(
            data["DedicatedIpPool"]
        )
    return out
