"""Generated from Smithy shape ``com.amazonaws.verifiedpermissions#GetPolicyStoreAliasInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_verifiedpermissions.types.alias


class GetPolicyStoreAliasInput(TypedDict, closed=True):
    alias_name: "capo_verifiedpermissions.types.alias.Alias"
    """<p>Specifies the name of the policy store alias that you want information about.</p> <note> <p>The alias name must always be prefixed with <code>policy-store-alias/</code>.</p> </note>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetPolicyStoreAliasInput) -> dict:
    out: dict = {}
    out["aliasName"] = value["alias_name"]
    return out
