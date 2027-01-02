"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#EnumConstraint``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appconfigcloudextension.types.allowed_values


class EnumConstraint(TypedDict, closed=True):
    allowed: "capo_appconfigcloudextension.types.allowed_values.AllowedValues"
    """The values allowed."""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EnumConstraint:
    out: EnumConstraint = {}  # type: ignore[typeddict-item]
    if data.get("allowed") is not None:
        import capo_appconfigcloudextension.types.allowed_values

        out["allowed"] = (
            capo_appconfigcloudextension.types.allowed_values._deserialize_aws_json_1_1(
                data["allowed"]
            )
        )
    else:
        out["allowed"] = []
    return out
