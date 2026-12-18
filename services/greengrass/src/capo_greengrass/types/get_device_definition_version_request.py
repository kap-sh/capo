"""Generated from Smithy shape ``com.amazonaws.greengrass#GetDeviceDefinitionVersionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class GetDeviceDefinitionVersionRequest(TypedDict, closed=True):
    device_definition_id: "capo_greengrass.types.__string.__string"
    """The ID of the device definition."""
    device_definition_version_id: "capo_greengrass.types.__string.__string"
    """The ID of the device definition version. This value maps to the ''Version'' property of the corresponding ''VersionInformation'' object, which is returned by ''ListDeviceDefinitionVersions'' requests. If the version is the last one that was associated with a device definition, the value also maps to the ''LatestVersion'' property of the corresponding ''DefinitionInformation'' object."""
    next_token: NotRequired["capo_greengrass.types.__string.__string"]
    """The token for the next set of results, or ''null'' if there are no additional results."""


# --- restJson1 ser/de ---
def serialize_json(value: GetDeviceDefinitionVersionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetDeviceDefinitionVersionRequest:
    out: GetDeviceDefinitionVersionRequest = {}  # type: ignore[typeddict-item]
    if data.get("DeviceDefinitionId") is not None:
        out["device_definition_id"] = data["DeviceDefinitionId"]
    else:
        out["device_definition_id"] = ""
    if data.get("DeviceDefinitionVersionId") is not None:
        out["device_definition_version_id"] = data["DeviceDefinitionVersionId"]
    else:
        out["device_definition_version_id"] = ""
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
