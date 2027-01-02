"""Generated from Smithy shape ``com.amazonaws.ram#ReplacePermissionAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ram.types.replace_permission_associations_work
    import capo_ram.types.string


class ReplacePermissionAssociationsResponse(TypedDict, closed=True):
    replace_permission_associations_work: NotRequired[
        "capo_ram.types.replace_permission_associations_work.ReplacePermissionAssociationsWork"
    ]
    """<p>Specifies a data structure that you can use to track the asynchronous tasks that RAM performs to complete this operation. You can use the <a>ListReplacePermissionAssociationsWork</a> operation and pass the <code>id</code> value returned in this structure.</p>"""
    client_token: NotRequired["capo_ram.types.string.String"]
    """<p>The idempotency identifier associated with this request. If you want to repeat the same operation in an idempotent manner then you must include this value in the <code>clientToken</code> request parameter of that later call. All other parameters must also have the same values that you used in the first call.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ReplacePermissionAssociationsResponse:
    out: ReplacePermissionAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("replacePermissionAssociationsWork") is not None:
        import capo_ram.types.replace_permission_associations_work

        out["replace_permission_associations_work"] = (
            capo_ram.types.replace_permission_associations_work._deserialize_json(
                data["replacePermissionAssociationsWork"]
            )
        )
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out
