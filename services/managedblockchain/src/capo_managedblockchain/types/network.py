"""Generated from Smithy shape ``com.amazonaws.managedblockchain#Network``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.arn_string
    import capo_managedblockchain.types.description_string
    import capo_managedblockchain.types.framework
    import capo_managedblockchain.types.framework_version_string
    import capo_managedblockchain.types.name_string
    import capo_managedblockchain.types.network_framework_attributes
    import capo_managedblockchain.types.network_status
    import capo_managedblockchain.types.output_tag_map
    import capo_managedblockchain.types.resource_id_string
    import capo_managedblockchain.types.string
    import capo_managedblockchain.types.timestamp
    import capo_managedblockchain.types.voting_policy


class Network(TypedDict, closed=True):
    id: NotRequired["capo_managedblockchain.types.resource_id_string.ResourceIdString"]
    """<p>The unique identifier of the network.</p>"""
    name: NotRequired["capo_managedblockchain.types.name_string.NameString"]
    """<p>The name of the network.</p>"""
    description: NotRequired[
        "capo_managedblockchain.types.description_string.DescriptionString"
    ]
    """<p>Attributes of the blockchain framework for the network.</p>"""
    framework: NotRequired["capo_managedblockchain.types.framework.Framework"]
    """<p>The blockchain framework that the network uses.</p>"""
    framework_version: NotRequired[
        "capo_managedblockchain.types.framework_version_string.FrameworkVersionString"
    ]
    """<p>The version of the blockchain framework that the network uses.</p>"""
    framework_attributes: NotRequired[
        "capo_managedblockchain.types.network_framework_attributes.NetworkFrameworkAttributes"
    ]
    """<p>Attributes of the blockchain framework that the network uses.</p>"""
    vpc_endpoint_service_name: NotRequired["capo_managedblockchain.types.string.String"]
    """<p>The VPC endpoint service name of the VPC endpoint service of the network. Members use the VPC endpoint service name to create a VPC endpoint to access network resources.</p>"""
    voting_policy: NotRequired[
        "capo_managedblockchain.types.voting_policy.VotingPolicy"
    ]
    """<p>The voting rules that the network uses to decide if a proposal is accepted.</p>"""
    status: NotRequired["capo_managedblockchain.types.network_status.NetworkStatus"]
    """<p>The current status of the network.</p>"""
    creation_date: NotRequired["capo_managedblockchain.types.timestamp.Timestamp"]
    """<p>The date and time that the network was created.</p>"""
    tags: NotRequired["capo_managedblockchain.types.output_tag_map.OutputTagMap"]
    """<p>Tags assigned to the network. Each tag consists of a key and optional value.</p> <p>For more information about tags, see <a href="https://docs.aws.amazon.com/managed-blockchain/latest/ethereum-dev/tagging-resources.html">Tagging Resources</a> in the <i>Amazon Managed Blockchain Ethereum Developer Guide</i>, or <a href="https://docs.aws.amazon.com/managed-blockchain/latest/hyperledger-fabric-dev/tagging-resources.html">Tagging Resources</a> in the <i>Amazon Managed Blockchain Hyperledger Fabric Developer Guide</i>.</p>"""
    arn: NotRequired["capo_managedblockchain.types.arn_string.ArnString"]
    """<p>The Amazon Resource Name (ARN) of the network. For more information about ARNs and their format, see <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html">Amazon Resource Names (ARNs)</a> in the <i>Amazon Web Services General Reference</i>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Network:
    out: Network = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Framework") is not None:
        import capo_managedblockchain.types.framework

        out["framework"] = capo_managedblockchain.types.framework._deserialize_json(
            data["Framework"]
        )
    if data.get("FrameworkVersion") is not None:
        out["framework_version"] = data["FrameworkVersion"]
    if data.get("FrameworkAttributes") is not None:
        import capo_managedblockchain.types.network_framework_attributes

        out["framework_attributes"] = (
            capo_managedblockchain.types.network_framework_attributes._deserialize_json(
                data["FrameworkAttributes"]
            )
        )
    if data.get("VpcEndpointServiceName") is not None:
        out["vpc_endpoint_service_name"] = data["VpcEndpointServiceName"]
    if data.get("VotingPolicy") is not None:
        import capo_managedblockchain.types.voting_policy

        out["voting_policy"] = (
            capo_managedblockchain.types.voting_policy._deserialize_json(
                data["VotingPolicy"]
            )
        )
    if data.get("Status") is not None:
        import capo_managedblockchain.types.network_status

        out["status"] = capo_managedblockchain.types.network_status._deserialize_json(
            data["Status"]
        )
    if data.get("CreationDate") is not None:
        import capo_managedblockchain.types.timestamp

        out["creation_date"] = capo_managedblockchain.types.timestamp._deserialize_json(
            data["CreationDate"]
        )
    if data.get("Tags") is not None:
        import capo_managedblockchain.types.output_tag_map

        out["tags"] = capo_managedblockchain.types.output_tag_map._deserialize_json(
            data["Tags"]
        )
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
