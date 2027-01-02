"""Generated from Smithy shape ``com.amazonaws.greengrass#Core``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__boolean
    import capo_greengrass.types.__string


class Core(TypedDict, closed=True):
    certificate_arn: NotRequired["capo_greengrass.types.__string.__string"]
    """The ARN of the certificate associated with the core."""
    id: NotRequired["capo_greengrass.types.__string.__string"]
    """A descriptive or arbitrary ID for the core. This value must be unique within the core definition version. Max length is 128 characters with pattern ''[a-zA-Z0-9:_-]+''."""
    sync_shadow: NotRequired["capo_greengrass.types.__boolean.__boolean"]
    """If true, the core's local shadow is automatically synced with the cloud."""
    thing_arn: NotRequired["capo_greengrass.types.__string.__string"]
    """The ARN of the thing which is the core."""


# --- restJson1 ser/de ---
def _serialize_json(value: Core) -> dict:
    out: dict = {}
    if "certificate_arn" in value:
        out["CertificateArn"] = value["certificate_arn"]
    if "id" in value:
        out["Id"] = value["id"]
    if "sync_shadow" in value:
        out["SyncShadow"] = value["sync_shadow"]
    if "thing_arn" in value:
        out["ThingArn"] = value["thing_arn"]
    return out


def _deserialize_json(data: dict) -> Core:
    out: Core = {}  # type: ignore[typeddict-item]
    if data.get("CertificateArn") is not None:
        out["certificate_arn"] = data["CertificateArn"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("SyncShadow") is not None:
        out["sync_shadow"] = data["SyncShadow"]
    if data.get("ThingArn") is not None:
        out["thing_arn"] = data["ThingArn"]
    return out
