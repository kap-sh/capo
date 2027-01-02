"""Generated from Smithy shape ``com.amazonaws.directoryservice#UpdateValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.os_update_settings


class UpdateValue(TypedDict, closed=True):
    os_update_settings: NotRequired[
        "capo_directory_service.types.os_update_settings.OSUpdateSettings"
    ]
    """<p> The OS update related settings. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateValue:
    out: UpdateValue = {}  # type: ignore[typeddict-item]
    if data.get("OSUpdateSettings") is not None:
        import capo_directory_service.types.os_update_settings

        out["os_update_settings"] = (
            capo_directory_service.types.os_update_settings._deserialize_aws_json_1_1(
                data["OSUpdateSettings"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> UpdateValue:
    out: UpdateValue = {}  # type: ignore[typeddict-item]
    if data.get("OSUpdateSettings") is not None:
        import capo_directory_service.types.os_update_settings

        out["os_update_settings"] = (
            capo_directory_service.types.os_update_settings._deserialize_cbor(
                data["OSUpdateSettings"]
            )
        )
    return out
