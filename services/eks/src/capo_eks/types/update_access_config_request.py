"""Generated from Smithy shape ``com.amazonaws.eks#UpdateAccessConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.authentication_mode


class UpdateAccessConfigRequest(TypedDict, closed=True):
    authentication_mode: NotRequired[
        "capo_eks.types.authentication_mode.AuthenticationMode"
    ]
    """<p>The desired authentication mode for the cluster.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateAccessConfigRequest) -> dict:
    out: dict = {}
    if "authentication_mode" in value:
        import capo_eks.types.authentication_mode

        out["authenticationMode"] = capo_eks.types.authentication_mode._serialize_json(
            value["authentication_mode"]
        )
    return out
