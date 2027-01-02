"""Generated from Smithy shape ``com.amazonaws.redshift#ModifyEndpointAccessMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.string
    import capo_redshift.types.vpc_security_group_id_list


class ModifyEndpointAccessMessage(TypedDict, closed=True):
    endpoint_name: NotRequired["capo_redshift.types.string.String"]
    """<p>The endpoint to be modified.</p>"""
    vpc_security_group_ids: NotRequired[
        "capo_redshift.types.vpc_security_group_id_list.VpcSecurityGroupIdList"
    ]
    """<p>The complete list of VPC security groups associated with the endpoint after the endpoint is modified.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ModifyEndpointAccessMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "endpoint_name" in value:
        pairs.append((f"{key_prefix}EndpointName", str(value["endpoint_name"])))
    if "vpc_security_group_ids" in value:
        import capo_redshift.types.vpc_security_group_id_list

        capo_redshift.types.vpc_security_group_id_list._serialize_query(
            value["vpc_security_group_ids"], pairs, f"{key_prefix}VpcSecurityGroupIds"
        )
