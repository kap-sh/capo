"""Generated from Smithy shape ``com.amazonaws.acm#ResourceIdentifier``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_acm.types.usage_target_resource_type


class ResourceIdentifier(TypedDict, closed=True):
    resource_type: "capo_acm.types.usage_target_resource_type.UsageTargetResourceType"
    """The type of the target."""
    value: "str"
    """The target's identifier, such as a host name."""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResourceIdentifier:
    out: ResourceIdentifier = {}  # type: ignore[typeddict-item]
    if data.get("ResourceType") is not None:
        import capo_acm.types.usage_target_resource_type

        out["resource_type"] = (
            capo_acm.types.usage_target_resource_type._deserialize_aws_json_1_1(
                data["ResourceType"]
            )
        )
    else:
        import typing

        out["resource_type"] = typing.cast(
            "capo_acm.types.usage_target_resource_type.UsageTargetResourceType", ""
        )
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    else:
        out["value"] = ""
    return out
