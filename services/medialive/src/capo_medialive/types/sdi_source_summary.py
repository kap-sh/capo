"""Generated from Smithy shape ``com.amazonaws.medialive#SdiSourceSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of__string
    import capo_medialive.types.__string
    import capo_medialive.types.sdi_source_mode
    import capo_medialive.types.sdi_source_state
    import capo_medialive.types.sdi_source_type


class SdiSourceSummary(TypedDict, closed=True):
    arn: NotRequired["capo_medialive.types.__string.__string"]
    """The ARN of this SdiSource. It is automatically assigned when the SdiSource is created."""
    id: NotRequired["capo_medialive.types.__string.__string"]
    """The ID of the SdiSource. Unique in the AWS account.The ID is the resource-id portion of the ARN."""
    inputs: NotRequired["capo_medialive.types.__list_of__string.__listOf__string"]
    """The list of inputs that are currently using this SDI source. This list will be empty if the SdiSource has just been deleted."""
    mode: NotRequired["capo_medialive.types.sdi_source_mode.SdiSourceMode"]
    """Applies only if the type is QUAD. The mode for handling the quad-link signal QUADRANT or INTERLEAVE."""
    name: NotRequired["capo_medialive.types.__string.__string"]
    """The name of the SdiSource."""
    state: NotRequired["capo_medialive.types.sdi_source_state.SdiSourceState"]
    """Specifies whether the SDI source is attached to an SDI input (IN_USE) or not (IDLE)."""
    type: NotRequired["capo_medialive.types.sdi_source_type.SdiSourceType"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SdiSourceSummary:
    out: SdiSourceSummary = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("inputs") is not None:
        import capo_medialive.types.__list_of__string

        out["inputs"] = capo_medialive.types.__list_of__string._deserialize_json(
            data["inputs"]
        )
    if data.get("mode") is not None:
        import capo_medialive.types.sdi_source_mode

        out["mode"] = capo_medialive.types.sdi_source_mode._deserialize_json(
            data["mode"]
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("state") is not None:
        import capo_medialive.types.sdi_source_state

        out["state"] = capo_medialive.types.sdi_source_state._deserialize_json(
            data["state"]
        )
    if data.get("type") is not None:
        import capo_medialive.types.sdi_source_type

        out["type"] = capo_medialive.types.sdi_source_type._deserialize_json(
            data["type"]
        )
    return out
