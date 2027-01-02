"""Generated from Smithy shape ``com.amazonaws.sagemakerfeaturestoreruntime#TtlDuration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_featurestore_runtime.types.ttl_duration_unit
    import capo_sagemaker_featurestore_runtime.types.ttl_duration_value


class TtlDuration(TypedDict, closed=True):
    unit: NotRequired[
        "capo_sagemaker_featurestore_runtime.types.ttl_duration_unit.TtlDurationUnit"
    ]
    """<p> <code>TtlDuration</code> time unit.</p>"""
    value: NotRequired[
        "capo_sagemaker_featurestore_runtime.types.ttl_duration_value.TtlDurationValue"
    ]
    """<p> <code>TtlDuration</code> time value.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TtlDuration) -> dict:
    out: dict = {}
    if "unit" in value:
        import capo_sagemaker_featurestore_runtime.types.ttl_duration_unit

        out["Unit"] = (
            capo_sagemaker_featurestore_runtime.types.ttl_duration_unit._serialize_json(
                value["unit"]
            )
        )
    if "value" in value:
        out["Value"] = value["value"]
    return out


def _deserialize_json(data: dict) -> TtlDuration:
    out: TtlDuration = {}  # type: ignore[typeddict-item]
    if data.get("Unit") is not None:
        import capo_sagemaker_featurestore_runtime.types.ttl_duration_unit

        out["unit"] = (
            capo_sagemaker_featurestore_runtime.types.ttl_duration_unit._deserialize_json(
                data["Unit"]
            )
        )
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
