"""Generated from Smithy shape ``com.amazonaws.qapps#PermissionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_qapps.types.action


class PermissionInput(TypedDict, closed=True):
    action: "capo_qapps.types.action.Action"
    """<p>The action associated with the permission.</p>"""
    principal: "str"
    """<p>The principal user to which the permission applies.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PermissionInput) -> dict:
    out: dict = {}
    import capo_qapps.types.action

    out["action"] = capo_qapps.types.action._serialize_json(value["action"])
    out["principal"] = value["principal"]
    return out
