"""Generated from Smithy shape ``com.amazonaws.quicksight#IdentityCenterConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.boolean


class IdentityCenterConfiguration(TypedDict, closed=True):
    enable_identity_propagation: NotRequired["capo_quicksight.types.boolean.Boolean"]
    """<p>A Boolean option that controls whether Trusted Identity Propagation should be used.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IdentityCenterConfiguration) -> dict:
    out: dict = {}
    if "enable_identity_propagation" in value:
        out["EnableIdentityPropagation"] = value["enable_identity_propagation"]
    return out


def _deserialize_json(data: dict) -> IdentityCenterConfiguration:
    out: IdentityCenterConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("EnableIdentityPropagation") is not None:
        out["enable_identity_propagation"] = data["EnableIdentityPropagation"]
    return out
