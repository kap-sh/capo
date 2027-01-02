"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ServiceSystemAssociatedMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.arn


class ServiceSystemAssociatedMetadata(TypedDict, closed=True):
    system_name: NotRequired["str"]
    """<p>The name of the associated system.</p>"""
    system_arn: NotRequired["capo_resiliencehubv2.types.arn.Arn"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServiceSystemAssociatedMetadata:
    out: ServiceSystemAssociatedMetadata = {}  # type: ignore[typeddict-item]
    if data.get("systemName") is not None:
        out["system_name"] = data["systemName"]
    if data.get("systemArn") is not None:
        out["system_arn"] = data["systemArn"]
    return out
