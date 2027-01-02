"""Generated from Smithy shape ``com.amazonaws.ec2#ConfirmProductInstanceResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.string

ConfirmProductInstanceResult = TypedDict(
    "ConfirmProductInstanceResult",
    {
        "return": NotRequired["capo_ec2.types.boolean.Boolean"],
        "owner_id": NotRequired["capo_ec2.types.string.String"],
    },
    closed=True,
)


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ConfirmProductInstanceResult:
    out: ConfirmProductInstanceResult = {}  # type: ignore[typeddict-item]
    child_return = el.find("return")
    if child_return is not None:
        out["return"] = (child_return.text or "").lower() == "true"
    child_owner_id = el.find("ownerId")
    if child_owner_id is not None:
        out["owner_id"] = str(child_owner_id.text or "")
    return out
