"""Generated from Smithy shape ``com.amazonaws.managedblockchain#MemberFrameworkAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.member_fabric_attributes


class MemberFrameworkAttributes(TypedDict, closed=True):
    fabric: NotRequired[
        "capo_managedblockchain.types.member_fabric_attributes.MemberFabricAttributes"
    ]
    """<p>Attributes of Hyperledger Fabric relevant to a member on a Managed Blockchain network that uses Hyperledger Fabric.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MemberFrameworkAttributes:
    out: MemberFrameworkAttributes = {}  # type: ignore[typeddict-item]
    if data.get("Fabric") is not None:
        import capo_managedblockchain.types.member_fabric_attributes

        out["fabric"] = (
            capo_managedblockchain.types.member_fabric_attributes._deserialize_json(
                data["Fabric"]
            )
        )
    return out
