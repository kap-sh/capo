"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#EffectivePreferredResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer.types.preferred_resource_name
    import capo_compute_optimizer.types.preferred_resource_values


class EffectivePreferredResource(TypedDict, closed=True):
    name: NotRequired[
        "capo_compute_optimizer.types.preferred_resource_name.PreferredResourceName"
    ]
    """<p> The name of the preferred resource list. </p>"""
    include_list: NotRequired[
        "capo_compute_optimizer.types.preferred_resource_values.PreferredResourceValues"
    ]
    """<p> The list of preferred resource values that you want considered as rightsizing recommendation candidates. </p>"""
    effective_include_list: NotRequired[
        "capo_compute_optimizer.types.preferred_resource_values.PreferredResourceValues"
    ]
    """<p> The expanded version of your preferred resource's include list. </p>"""
    exclude_list: NotRequired[
        "capo_compute_optimizer.types.preferred_resource_values.PreferredResourceValues"
    ]
    """<p> The list of preferred resources values that you want excluded from rightsizing recommendation candidates. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> EffectivePreferredResource:
    out: EffectivePreferredResource = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        import capo_compute_optimizer.types.preferred_resource_name

        out["name"] = (
            capo_compute_optimizer.types.preferred_resource_name._deserialize_aws_json_1_0(
                data["name"]
            )
        )
    if data.get("includeList") is not None:
        import capo_compute_optimizer.types.preferred_resource_values

        out["include_list"] = (
            capo_compute_optimizer.types.preferred_resource_values._deserialize_aws_json_1_0(
                data["includeList"]
            )
        )
    if data.get("effectiveIncludeList") is not None:
        import capo_compute_optimizer.types.preferred_resource_values

        out["effective_include_list"] = (
            capo_compute_optimizer.types.preferred_resource_values._deserialize_aws_json_1_0(
                data["effectiveIncludeList"]
            )
        )
    if data.get("excludeList") is not None:
        import capo_compute_optimizer.types.preferred_resource_values

        out["exclude_list"] = (
            capo_compute_optimizer.types.preferred_resource_values._deserialize_aws_json_1_0(
                data["excludeList"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> EffectivePreferredResource:
    out: EffectivePreferredResource = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        import capo_compute_optimizer.types.preferred_resource_name

        out["name"] = (
            capo_compute_optimizer.types.preferred_resource_name._deserialize_cbor(
                data["name"]
            )
        )
    if data.get("includeList") is not None:
        import capo_compute_optimizer.types.preferred_resource_values

        out["include_list"] = (
            capo_compute_optimizer.types.preferred_resource_values._deserialize_cbor(
                data["includeList"]
            )
        )
    if data.get("effectiveIncludeList") is not None:
        import capo_compute_optimizer.types.preferred_resource_values

        out["effective_include_list"] = (
            capo_compute_optimizer.types.preferred_resource_values._deserialize_cbor(
                data["effectiveIncludeList"]
            )
        )
    if data.get("excludeList") is not None:
        import capo_compute_optimizer.types.preferred_resource_values

        out["exclude_list"] = (
            capo_compute_optimizer.types.preferred_resource_values._deserialize_cbor(
                data["excludeList"]
            )
        )
    return out
