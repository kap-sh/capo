"""Generated from Smithy shape ``com.amazonaws.codeconnections#VpcConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeconnections.types.security_group_ids
    import capo_codeconnections.types.subnet_ids
    import capo_codeconnections.types.tls_certificate
    import capo_codeconnections.types.vpc_id


class VpcConfiguration(TypedDict, closed=True):
    vpc_id: "capo_codeconnections.types.vpc_id.VpcId"
    """<p>The ID of the Amazon VPC connected to the infrastructure where your provider type is installed.</p>"""
    subnet_ids: "capo_codeconnections.types.subnet_ids.SubnetIds"
    """<p>The ID of the subnet or subnets associated with the Amazon VPC connected to the infrastructure where your provider type is installed.</p>"""
    security_group_ids: "capo_codeconnections.types.security_group_ids.SecurityGroupIds"
    """<p>The ID of the security group or security groups associated with the Amazon VPC connected to the infrastructure where your provider type is installed.</p>"""
    tls_certificate: NotRequired[
        "capo_codeconnections.types.tls_certificate.TlsCertificate"
    ]
    """<p>The value of the Transport Layer Security (TLS) certificate associated with the infrastructure where your provider type is installed.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: VpcConfiguration) -> dict:
    out: dict = {}
    out["VpcId"] = value["vpc_id"]
    import capo_codeconnections.types.subnet_ids

    out["SubnetIds"] = capo_codeconnections.types.subnet_ids._serialize_aws_json_1_0(
        value["subnet_ids"]
    )
    import capo_codeconnections.types.security_group_ids

    out["SecurityGroupIds"] = (
        capo_codeconnections.types.security_group_ids._serialize_aws_json_1_0(
            value["security_group_ids"]
        )
    )
    if "tls_certificate" in value:
        out["TlsCertificate"] = value["tls_certificate"]
    return out


def _deserialize_aws_json_1_0(data: dict) -> VpcConfiguration:
    out: VpcConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("VpcId") is not None:
        out["vpc_id"] = data["VpcId"]
    else:
        out["vpc_id"] = ""
    if data.get("SubnetIds") is not None:
        import capo_codeconnections.types.subnet_ids

        out["subnet_ids"] = (
            capo_codeconnections.types.subnet_ids._deserialize_aws_json_1_0(
                data["SubnetIds"]
            )
        )
    else:
        out["subnet_ids"] = []
    if data.get("SecurityGroupIds") is not None:
        import capo_codeconnections.types.security_group_ids

        out["security_group_ids"] = (
            capo_codeconnections.types.security_group_ids._deserialize_aws_json_1_0(
                data["SecurityGroupIds"]
            )
        )
    else:
        out["security_group_ids"] = []
    if data.get("TlsCertificate") is not None:
        out["tls_certificate"] = data["TlsCertificate"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: VpcConfiguration) -> dict:
    out: dict = {}
    out["VpcId"] = value["vpc_id"]
    import capo_codeconnections.types.subnet_ids

    out["SubnetIds"] = capo_codeconnections.types.subnet_ids._serialize_cbor(
        value["subnet_ids"]
    )
    import capo_codeconnections.types.security_group_ids

    out["SecurityGroupIds"] = (
        capo_codeconnections.types.security_group_ids._serialize_cbor(
            value["security_group_ids"]
        )
    )
    if "tls_certificate" in value:
        out["TlsCertificate"] = value["tls_certificate"]
    return out


def _deserialize_cbor(data: dict) -> VpcConfiguration:
    out: VpcConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("VpcId") is not None:
        out["vpc_id"] = data["VpcId"]
    else:
        out["vpc_id"] = ""
    if data.get("SubnetIds") is not None:
        import capo_codeconnections.types.subnet_ids

        out["subnet_ids"] = capo_codeconnections.types.subnet_ids._deserialize_cbor(
            data["SubnetIds"]
        )
    else:
        out["subnet_ids"] = []
    if data.get("SecurityGroupIds") is not None:
        import capo_codeconnections.types.security_group_ids

        out["security_group_ids"] = (
            capo_codeconnections.types.security_group_ids._deserialize_cbor(
                data["SecurityGroupIds"]
            )
        )
    else:
        out["security_group_ids"] = []
    if data.get("TlsCertificate") is not None:
        out["tls_certificate"] = data["TlsCertificate"]
    return out
