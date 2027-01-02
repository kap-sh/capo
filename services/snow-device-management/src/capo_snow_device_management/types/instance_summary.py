"""Generated from Smithy shape ``com.amazonaws.snowdevicemanagement#InstanceSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_snow_device_management.types.instance


class InstanceSummary(TypedDict, closed=True):
    instance: NotRequired["capo_snow_device_management.types.instance.Instance"]
    """<p>A structure containing details about the instance.</p>"""
    last_updated_at: NotRequired["datetime.datetime"]
    """<p>When the instance summary was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InstanceSummary:
    out: InstanceSummary = {}  # type: ignore[typeddict-item]
    if data.get("instance") is not None:
        import capo_snow_device_management.types.instance

        out["instance"] = capo_snow_device_management.types.instance._deserialize_json(
            data["instance"]
        )
    if data.get("lastUpdatedAt") is not None:
        import capo_snow_device_management.types._prelude.timestamp

        out["last_updated_at"] = (
            capo_snow_device_management.types._prelude.timestamp._deserialize_json(
                data["lastUpdatedAt"]
            )
        )
    return out
