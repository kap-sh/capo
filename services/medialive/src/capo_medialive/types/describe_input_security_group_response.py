"""Generated from Smithy shape ``com.amazonaws.medialive#DescribeInputSecurityGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of__string
    import capo_medialive.types.__list_of_input_whitelist_rule
    import capo_medialive.types.__string
    import capo_medialive.types.input_security_group_state
    import capo_medialive.types.tags


class DescribeInputSecurityGroupResponse(TypedDict, closed=True):
    arn: NotRequired["capo_medialive.types.__string.__string"]
    """Unique ARN of Input Security Group"""
    id: NotRequired["capo_medialive.types.__string.__string"]
    """The Id of the Input Security Group"""
    inputs: NotRequired["capo_medialive.types.__list_of__string.__listOf__string"]
    """The list of inputs currently using this Input Security Group."""
    state: NotRequired[
        "capo_medialive.types.input_security_group_state.InputSecurityGroupState"
    ]
    """The current state of the Input Security Group."""
    tags: NotRequired["capo_medialive.types.tags.Tags"]
    """A collection of key-value pairs."""
    whitelist_rules: NotRequired[
        "capo_medialive.types.__list_of_input_whitelist_rule.__listOfInputWhitelistRule"
    ]
    """Whitelist rules and their sync status"""
    channels: NotRequired["capo_medialive.types.__list_of__string.__listOf__string"]
    """The list of channels currently using this Input Security Group as their channel security group."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeInputSecurityGroupResponse:
    out: DescribeInputSecurityGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("inputs") is not None:
        import capo_medialive.types.__list_of__string

        out["inputs"] = capo_medialive.types.__list_of__string._deserialize_json(
            data["inputs"]
        )
    if data.get("state") is not None:
        import capo_medialive.types.input_security_group_state

        out["state"] = (
            capo_medialive.types.input_security_group_state._deserialize_json(
                data["state"]
            )
        )
    if data.get("tags") is not None:
        import capo_medialive.types.tags

        out["tags"] = capo_medialive.types.tags._deserialize_json(data["tags"])
    if data.get("whitelistRules") is not None:
        import capo_medialive.types.__list_of_input_whitelist_rule

        out["whitelist_rules"] = (
            capo_medialive.types.__list_of_input_whitelist_rule._deserialize_json(
                data["whitelistRules"]
            )
        )
    if data.get("channels") is not None:
        import capo_medialive.types.__list_of__string

        out["channels"] = capo_medialive.types.__list_of__string._deserialize_json(
            data["channels"]
        )
    return out
