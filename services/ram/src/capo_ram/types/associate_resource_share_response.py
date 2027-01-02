"""Generated from Smithy shape ``com.amazonaws.ram#AssociateResourceShareResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ram.types.resource_share_association_list
    import capo_ram.types.string


class AssociateResourceShareResponse(TypedDict, closed=True):
    resource_share_associations: NotRequired[
        "capo_ram.types.resource_share_association_list.ResourceShareAssociationList"
    ]
    """<p>An array of objects that contain information about the associations.</p>"""
    client_token: NotRequired["capo_ram.types.string.String"]
    """<p>The idempotency identifier associated with this request. If you want to repeat the same operation in an idempotent manner then you must include this value in the <code>clientToken</code> request parameter of that later call. All other parameters must also have the same values that you used in the first call.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssociateResourceShareResponse:
    out: AssociateResourceShareResponse = {}  # type: ignore[typeddict-item]
    if data.get("resourceShareAssociations") is not None:
        import capo_ram.types.resource_share_association_list

        out["resource_share_associations"] = (
            capo_ram.types.resource_share_association_list._deserialize_json(
                data["resourceShareAssociations"]
            )
        )
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out
