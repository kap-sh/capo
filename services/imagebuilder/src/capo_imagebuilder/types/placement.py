"""Generated from Smithy shape ``com.amazonaws.imagebuilder#Placement``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.non_empty_string
    import capo_imagebuilder.types.tenancy_type


class Placement(TypedDict, closed=True):
    availability_zone: NotRequired[
        "capo_imagebuilder.types.non_empty_string.NonEmptyString"
    ]
    """<p>The Availability Zone where your build and test instances will launch.</p>"""
    tenancy: NotRequired["capo_imagebuilder.types.tenancy_type.TenancyType"]
    """<p>The tenancy of the instance. An instance with a tenancy of <code>dedicated</code> runs on single-tenant hardware. An instance with a tenancy of <code>host</code> runs on a Dedicated Host.</p> <p>If tenancy is set to <code>host</code>, then you can optionally specify one target for placement – either host ID or host resource group ARN. If automatic placement is enabled for your host, and you don't specify any placement target, Amazon EC2 will try to find an available host for your build and test instances.</p>"""
    host_id: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The ID of the Dedicated Host on which build and test instances run. This only applies if <code>tenancy</code> is <code>host</code>.</p>"""
    host_resource_group_arn: NotRequired[
        "capo_imagebuilder.types.non_empty_string.NonEmptyString"
    ]
    """<p>The Amazon Resource Name (ARN) of the host resource group in which to launch build and test instances. This only applies if <code>tenancy</code> is <code>host</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Placement) -> dict:
    out: dict = {}
    if "availability_zone" in value:
        out["availabilityZone"] = value["availability_zone"]
    if "tenancy" in value:
        import capo_imagebuilder.types.tenancy_type

        out["tenancy"] = capo_imagebuilder.types.tenancy_type._serialize_json(
            value["tenancy"]
        )
    if "host_id" in value:
        out["hostId"] = value["host_id"]
    if "host_resource_group_arn" in value:
        out["hostResourceGroupArn"] = value["host_resource_group_arn"]
    return out


def _deserialize_json(data: dict) -> Placement:
    out: Placement = {}  # type: ignore[typeddict-item]
    if data.get("availabilityZone") is not None:
        out["availability_zone"] = data["availabilityZone"]
    if data.get("tenancy") is not None:
        import capo_imagebuilder.types.tenancy_type

        out["tenancy"] = capo_imagebuilder.types.tenancy_type._deserialize_json(
            data["tenancy"]
        )
    if data.get("hostId") is not None:
        out["host_id"] = data["hostId"]
    if data.get("hostResourceGroupArn") is not None:
        out["host_resource_group_arn"] = data["hostResourceGroupArn"]
    return out
