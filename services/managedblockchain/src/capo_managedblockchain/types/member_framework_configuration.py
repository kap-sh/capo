"""Generated from Smithy shape ``com.amazonaws.managedblockchain#MemberFrameworkConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.member_fabric_configuration


class MemberFrameworkConfiguration(TypedDict, closed=True):
    fabric: NotRequired[
        "capo_managedblockchain.types.member_fabric_configuration.MemberFabricConfiguration"
    ]
    """<p>Attributes of Hyperledger Fabric for a member on a Managed Blockchain network that uses Hyperledger Fabric.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MemberFrameworkConfiguration) -> dict:
    out: dict = {}
    if "fabric" in value:
        import capo_managedblockchain.types.member_fabric_configuration

        out["Fabric"] = (
            capo_managedblockchain.types.member_fabric_configuration._serialize_json(
                value["fabric"]
            )
        )
    return out


def _redact_sensitive(value: MemberFrameworkConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "fabric" in value:
        import capo_managedblockchain.types.member_fabric_configuration

        out["fabric"] = (
            capo_managedblockchain.types.member_fabric_configuration._redact_sensitive(
                value["fabric"]
            )
        )
    return out
