"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ServiceResourcesDisassociatedMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.resource_type_list


class ServiceResourcesDisassociatedMetadata(TypedDict, closed=True):
    resource_count: NotRequired["int"]
    """<p>The number of resources disassociated.</p>"""
    resource_types: NotRequired[
        "capo_resiliencehubv2.types.resource_type_list.ResourceTypeList"
    ]
    """<p>The types of resources disassociated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServiceResourcesDisassociatedMetadata:
    out: ServiceResourcesDisassociatedMetadata = {}  # type: ignore[typeddict-item]
    if data.get("resourceCount") is not None:
        out["resource_count"] = data["resourceCount"]
    if data.get("resourceTypes") is not None:
        import capo_resiliencehubv2.types.resource_type_list

        out["resource_types"] = (
            capo_resiliencehubv2.types.resource_type_list._deserialize_json(
                data["resourceTypes"]
            )
        )
    return out
