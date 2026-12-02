"""Generated from Smithy shape ``com.amazonaws.ecrpublic#Resource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.resource_details
    import capo_ecr_public.types.type


class Resource(TypedDict, closed=True):
    details: NotRequired["capo_ecr_public.types.resource_details.ResourceDetails"]
    """<p>An object that contains details about the resource involved in a finding.</p>"""
    type: NotRequired["capo_ecr_public.types.type.Type"]
    """<p>The type of resource.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: Resource) -> dict:
    out: dict = {}
    if "details" in value:
        import capo_ecr_public.types.resource_details

        out["details"] = capo_ecr_public.types.resource_details.serialize_aws_json_1_1(
            value["details"]
        )
    if "type" in value:
        out["type"] = value["type"]
    return out


def deserialize_aws_json_1_1(data: dict) -> Resource:
    out: Resource = {}  # type: ignore[typeddict-item]
    if data.get("details") is not None:
        import capo_ecr_public.types.resource_details

        out["details"] = (
            capo_ecr_public.types.resource_details.deserialize_aws_json_1_1(
                data["details"]
            )
        )
    if data.get("type") is not None:
        out["type"] = data["type"]
    return out
