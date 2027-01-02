"""Generated from Smithy shape ``com.amazonaws.opensearch#SoftwareUpdateOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.boolean


class SoftwareUpdateOptions(TypedDict, closed=True):
    auto_software_update_enabled: NotRequired["capo_opensearch.types.boolean.Boolean"]
    """<p>Whether automatic service software updates are enabled for the domain.</p>"""
    use_latest_service_software_for_blue_green: NotRequired[
        "capo_opensearch.types.boolean.Boolean"
    ]
    """<p>Whether the domain should use the latest service software version during a blue/green deployment. If enabled, the domain will automatically use the latest available service software when a blue/green deployment is triggered.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SoftwareUpdateOptions) -> dict:
    out: dict = {}
    if "auto_software_update_enabled" in value:
        out["AutoSoftwareUpdateEnabled"] = value["auto_software_update_enabled"]
    if "use_latest_service_software_for_blue_green" in value:
        out["UseLatestServiceSoftwareForBlueGreen"] = value[
            "use_latest_service_software_for_blue_green"
        ]
    return out


def _deserialize_json(data: dict) -> SoftwareUpdateOptions:
    out: SoftwareUpdateOptions = {}  # type: ignore[typeddict-item]
    if data.get("AutoSoftwareUpdateEnabled") is not None:
        out["auto_software_update_enabled"] = data["AutoSoftwareUpdateEnabled"]
    if data.get("UseLatestServiceSoftwareForBlueGreen") is not None:
        out["use_latest_service_software_for_blue_green"] = data[
            "UseLatestServiceSoftwareForBlueGreen"
        ]
    return out
