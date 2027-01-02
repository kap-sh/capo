"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ServiceSystemDisassociatedMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.arn


class ServiceSystemDisassociatedMetadata(TypedDict, closed=True):
    system_id: NotRequired["str"]
    """<p>The identifier of the disassociated system.</p>"""
    system_name: NotRequired["str"]
    """<p>The name of the disassociated system.</p>"""
    system_arn: NotRequired["capo_resiliencehubv2.types.arn.Arn"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServiceSystemDisassociatedMetadata:
    out: ServiceSystemDisassociatedMetadata = {}  # type: ignore[typeddict-item]
    if data.get("systemId") is not None:
        out["system_id"] = data["systemId"]
    if data.get("systemName") is not None:
        out["system_name"] = data["systemName"]
    if data.get("systemArn") is not None:
        out["system_arn"] = data["systemArn"]
    return out
