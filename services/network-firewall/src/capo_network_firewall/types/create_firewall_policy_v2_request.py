"""Generated from Smithy shape ``com.amazonaws.networkfirewall#CreateFirewallPolicyV2Request``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_network_firewall.types.boolean
    import capo_network_firewall.types.description
    import capo_network_firewall.types.encryption_configuration
    import capo_network_firewall.types.firewall_policy_v2
    import capo_network_firewall.types.resource_name
    import capo_network_firewall.types.tag_list


class CreateFirewallPolicyV2Request(TypedDict, closed=True):
    firewall_policy_v2_name: "capo_network_firewall.types.resource_name.ResourceName"
    """<p>The descriptive name of the Next Generation policy. You can't change the name of a firewall policy after you create it.</p>"""
    firewall_policy_v2: (
        "capo_network_firewall.types.firewall_policy_v2.FirewallPolicyV2"
    )
    """<p>The rule groups and other settings that define the Next Generation policy.</p>"""
    description: NotRequired["capo_network_firewall.types.description.Description"]
    """<p>A description of the firewall policy.</p>"""
    tags: NotRequired["capo_network_firewall.types.tag_list.TagList"]
    """<p>The key:value pairs to associate with the resource.</p>"""
    dry_run: NotRequired["capo_network_firewall.types.boolean.Boolean"]
    """<p>Indicates whether you want Network Firewall to just check the validity of the request, rather than run the request. </p> <p>If set to <code>TRUE</code>, Network Firewall checks whether the request can run successfully, but doesn't actually make the requested changes. The call returns the value that the request would return if you ran it with dry run set to <code>FALSE</code>, but doesn't make additions or changes to your resources. This option allows you to make sure that you have the required permissions to run the request and that your request parameters are valid. </p> <p>If set to <code>FALSE</code>, Network Firewall makes the requested changes to your resources. </p>"""
    encryption_configuration: NotRequired[
        "capo_network_firewall.types.encryption_configuration.EncryptionConfiguration"
    ]
    """<p>A complex type that contains settings for encryption of your firewall policy resources.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CreateFirewallPolicyV2Request) -> dict:
    out: dict = {}
    out["FirewallPolicyV2Name"] = value["firewall_policy_v2_name"]
    import capo_network_firewall.types.firewall_policy_v2

    out["FirewallPolicyV2"] = (
        capo_network_firewall.types.firewall_policy_v2._serialize_aws_json_1_0(
            value["firewall_policy_v2"]
        )
    )
    if "description" in value:
        out["Description"] = value["description"]
    if "tags" in value:
        import capo_network_firewall.types.tag_list

        out["Tags"] = capo_network_firewall.types.tag_list._serialize_aws_json_1_0(
            value["tags"]
        )
    if "dry_run" in value:
        out["DryRun"] = value["dry_run"]
    if "encryption_configuration" in value:
        import capo_network_firewall.types.encryption_configuration

        out["EncryptionConfiguration"] = (
            capo_network_firewall.types.encryption_configuration._serialize_aws_json_1_0(
                value["encryption_configuration"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateFirewallPolicyV2Request) -> dict:
    out: dict = {}
    out["FirewallPolicyV2Name"] = value["firewall_policy_v2_name"]
    import capo_network_firewall.types.firewall_policy_v2

    out["FirewallPolicyV2"] = (
        capo_network_firewall.types.firewall_policy_v2._serialize_cbor(
            value["firewall_policy_v2"]
        )
    )
    if "description" in value:
        out["Description"] = value["description"]
    if "tags" in value:
        import capo_network_firewall.types.tag_list

        out["Tags"] = capo_network_firewall.types.tag_list._serialize_cbor(
            value["tags"]
        )
    if "dry_run" in value:
        out["DryRun"] = value["dry_run"]
    if "encryption_configuration" in value:
        import capo_network_firewall.types.encryption_configuration

        out["EncryptionConfiguration"] = (
            capo_network_firewall.types.encryption_configuration._serialize_cbor(
                value["encryption_configuration"]
            )
        )
    return out
