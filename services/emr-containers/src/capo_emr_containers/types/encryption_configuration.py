"""Generated from Smithy shape ``com.amazonaws.emrcontainers#EncryptionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr_containers.types.in_transit_encryption_configuration


class EncryptionConfiguration(TypedDict, closed=True):
    in_transit_encryption_configuration: NotRequired[
        "capo_emr_containers.types.in_transit_encryption_configuration.InTransitEncryptionConfiguration"
    ]
    """<p>In-transit encryption-related input for the security configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EncryptionConfiguration) -> dict:
    out: dict = {}
    if "in_transit_encryption_configuration" in value:
        import capo_emr_containers.types.in_transit_encryption_configuration

        out["inTransitEncryptionConfiguration"] = (
            capo_emr_containers.types.in_transit_encryption_configuration._serialize_json(
                value["in_transit_encryption_configuration"]
            )
        )
    return out


def _deserialize_json(data: dict) -> EncryptionConfiguration:
    out: EncryptionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("inTransitEncryptionConfiguration") is not None:
        import capo_emr_containers.types.in_transit_encryption_configuration

        out["in_transit_encryption_configuration"] = (
            capo_emr_containers.types.in_transit_encryption_configuration._deserialize_json(
                data["inTransitEncryptionConfiguration"]
            )
        )
    return out
