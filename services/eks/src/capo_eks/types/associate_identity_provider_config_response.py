"""Generated from Smithy shape ``com.amazonaws.eks#AssociateIdentityProviderConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.tag_map
    import capo_eks.types.update


class AssociateIdentityProviderConfigResponse(TypedDict, closed=True):
    update: NotRequired["capo_eks.types.update.Update"]
    tags: NotRequired["capo_eks.types.tag_map.TagMap"]
    """<p>The tags for the resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssociateIdentityProviderConfigResponse:
    out: AssociateIdentityProviderConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("update") is not None:
        import capo_eks.types.update

        out["update"] = capo_eks.types.update._deserialize_json(data["update"])
    if data.get("tags") is not None:
        import capo_eks.types.tag_map

        out["tags"] = capo_eks.types.tag_map._deserialize_json(data["tags"])
    return out
