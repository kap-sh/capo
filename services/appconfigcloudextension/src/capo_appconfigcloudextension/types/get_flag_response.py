"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#GetFlagResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appconfigcloudextension.types.flag_attributes


class GetFlagResponse(TypedDict, closed=True):
    enabled: "bool"
    """Whether the flag is enabled."""
    variant: NotRequired["str"]
    """The name of the variant the request context matched, absent when the flag has no variants."""
    attributes: NotRequired[
        "capo_appconfigcloudextension.types.flag_attributes.FlagAttributes"
    ]
    """The flag's attribute values, by attribute key, absent when the flag has none."""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetFlagResponse:
    out: GetFlagResponse = {}  # type: ignore[typeddict-item]
    if data.get("enabled") is not None:
        out["enabled"] = data["enabled"]
    else:
        out["enabled"] = False
    if data.get("variant") is not None:
        out["variant"] = data["variant"]
    if data.get("attributes") is not None:
        import capo_appconfigcloudextension.types.flag_attributes

        out["attributes"] = (
            capo_appconfigcloudextension.types.flag_attributes._deserialize_aws_json_1_1(
                data["attributes"]
            )
        )
    return out
