"""Generated from Smithy shape ``com.amazonaws.lambda#InstanceRequirements``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.architectures_list
    import capo_lambda.types.instance_type_set


class InstanceRequirements(TypedDict, closed=True):
    architectures: NotRequired["capo_lambda.types.architectures_list.ArchitecturesList"]
    """<p>A list of supported CPU architectures for compute instances. Valid values include <code>x86_64</code> and <code>arm64</code>.</p>"""
    allowed_instance_types: NotRequired[
        "capo_lambda.types.instance_type_set.InstanceTypeSet"
    ]
    """<p>A list of EC2 instance types that the capacity provider is allowed to use. You can use wildcards to specify an instance family, for example <code>g6.*</code>. If not specified, all compatible instance types are allowed.</p>"""
    excluded_instance_types: NotRequired[
        "capo_lambda.types.instance_type_set.InstanceTypeSet"
    ]
    """<p>A list of EC2 instance types that the capacity provider should not use, even if they meet other requirements. You can use wildcards to specify an instance family, for example <code>g6.*</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: InstanceRequirements) -> dict:
    out: dict = {}
    if "architectures" in value:
        import capo_lambda.types.architectures_list

        out["Architectures"] = capo_lambda.types.architectures_list._serialize_json(
            value["architectures"]
        )
    if "allowed_instance_types" in value:
        import capo_lambda.types.instance_type_set

        out["AllowedInstanceTypes"] = (
            capo_lambda.types.instance_type_set._serialize_json(
                value["allowed_instance_types"]
            )
        )
    if "excluded_instance_types" in value:
        import capo_lambda.types.instance_type_set

        out["ExcludedInstanceTypes"] = (
            capo_lambda.types.instance_type_set._serialize_json(
                value["excluded_instance_types"]
            )
        )
    return out


def _deserialize_json(data: dict) -> InstanceRequirements:
    out: InstanceRequirements = {}  # type: ignore[typeddict-item]
    if data.get("Architectures") is not None:
        import capo_lambda.types.architectures_list

        out["architectures"] = capo_lambda.types.architectures_list._deserialize_json(
            data["Architectures"]
        )
    if data.get("AllowedInstanceTypes") is not None:
        import capo_lambda.types.instance_type_set

        out["allowed_instance_types"] = (
            capo_lambda.types.instance_type_set._deserialize_json(
                data["AllowedInstanceTypes"]
            )
        )
    if data.get("ExcludedInstanceTypes") is not None:
        import capo_lambda.types.instance_type_set

        out["excluded_instance_types"] = (
            capo_lambda.types.instance_type_set._deserialize_json(
                data["ExcludedInstanceTypes"]
            )
        )
    return out
