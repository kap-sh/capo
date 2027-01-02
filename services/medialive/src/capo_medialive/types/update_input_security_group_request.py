"""Generated from Smithy shape ``com.amazonaws.medialive#UpdateInputSecurityGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_input_whitelist_rule_cidr
    import capo_medialive.types.__string
    import capo_medialive.types.tags


class UpdateInputSecurityGroupRequest(TypedDict, closed=True):
    input_security_group_id: "capo_medialive.types.__string.__string"
    """The id of the Input Security Group to update."""
    tags: NotRequired["capo_medialive.types.tags.Tags"]
    """A collection of key-value pairs."""
    whitelist_rules: NotRequired[
        "capo_medialive.types.__list_of_input_whitelist_rule_cidr.__listOfInputWhitelistRuleCidr"
    ]
    """List of IPv4 CIDR addresses to whitelist"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateInputSecurityGroupRequest) -> dict:
    out: dict = {}
    if "tags" in value:
        import capo_medialive.types.tags

        out["tags"] = capo_medialive.types.tags._serialize_json(value["tags"])
    if "whitelist_rules" in value:
        import capo_medialive.types.__list_of_input_whitelist_rule_cidr

        out["whitelistRules"] = (
            capo_medialive.types.__list_of_input_whitelist_rule_cidr._serialize_json(
                value["whitelist_rules"]
            )
        )
    return out
