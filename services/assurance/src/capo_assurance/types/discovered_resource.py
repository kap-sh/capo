"""Generated from Smithy shape ``com.amazonaws.assurance#DiscoveredResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.aws_account_id


class DiscoveredResource(TypedDict, closed=True):
    resource_identifier: "str"
    """<p>The identifier (typically the ARN) of the resource.</p>"""
    resource_type: "str"
    """<p>The resource type, in lowercase <code>service:type</code> form (for example, <code>s3:bucket</code>). This is the form that <code>resourcetype:</code> filters use.</p>"""
    account_id: NotRequired["capo_assurance.types.aws_account_id.AwsAccountId"]
    """<p>The AWS account the resource belongs to.</p>"""
    region: NotRequired["str"]
    """<p>The AWS Region that the resource is in. The value is <code>global</code> for global resources such as IAM.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DiscoveredResource) -> dict:
    out: dict = {}
    out["resourceIdentifier"] = value["resource_identifier"]
    out["resourceType"] = value["resource_type"]
    if "account_id" in value:
        out["accountId"] = value["account_id"]
    if "region" in value:
        out["region"] = value["region"]
    return out


def deserialize_cbor(data: dict) -> DiscoveredResource:
    out: DiscoveredResource = {}  # type: ignore[typeddict-item]
    if data.get("resourceIdentifier") is not None:
        out["resource_identifier"] = data["resourceIdentifier"]
    else:
        out["resource_identifier"] = ""
    if data.get("resourceType") is not None:
        out["resource_type"] = data["resourceType"]
    else:
        out["resource_type"] = ""
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("region") is not None:
        out["region"] = data["region"]
    return out
