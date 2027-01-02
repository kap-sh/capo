"""Generated from Smithy shape ``com.amazonaws.medialive#InputAttachment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of__string
    import capo_medialive.types.__string
    import capo_medialive.types.automatic_input_failover_settings
    import capo_medialive.types.input_settings


class InputAttachment(TypedDict, closed=True):
    automatic_input_failover_settings: NotRequired[
        "capo_medialive.types.automatic_input_failover_settings.AutomaticInputFailoverSettings"
    ]
    """User-specified settings for defining what the conditions are for declaring the input unhealthy and failing over to a different input."""
    input_attachment_name: NotRequired["capo_medialive.types.__string.__string"]
    """User-specified name for the attachment. This is required if the user wants to use this input in an input switch action."""
    input_id: NotRequired["capo_medialive.types.__string.__string"]
    """The ID of the input"""
    input_settings: NotRequired["capo_medialive.types.input_settings.InputSettings"]
    """Settings of an input (caption selector, etc.)"""
    logical_interface_names: NotRequired[
        "capo_medialive.types.__list_of__string.__listOf__string"
    ]
    """Optional assignment of an input to a logical interface on the Node. Only applies to on premises channels."""


# --- restJson1 ser/de ---
def _serialize_json(value: InputAttachment) -> dict:
    out: dict = {}
    if "automatic_input_failover_settings" in value:
        import capo_medialive.types.automatic_input_failover_settings

        out["automaticInputFailoverSettings"] = (
            capo_medialive.types.automatic_input_failover_settings._serialize_json(
                value["automatic_input_failover_settings"]
            )
        )
    if "input_attachment_name" in value:
        out["inputAttachmentName"] = value["input_attachment_name"]
    if "input_id" in value:
        out["inputId"] = value["input_id"]
    if "input_settings" in value:
        import capo_medialive.types.input_settings

        out["inputSettings"] = capo_medialive.types.input_settings._serialize_json(
            value["input_settings"]
        )
    if "logical_interface_names" in value:
        import capo_medialive.types.__list_of__string

        out["logicalInterfaceNames"] = (
            capo_medialive.types.__list_of__string._serialize_json(
                value["logical_interface_names"]
            )
        )
    return out


def _deserialize_json(data: dict) -> InputAttachment:
    out: InputAttachment = {}  # type: ignore[typeddict-item]
    if data.get("automaticInputFailoverSettings") is not None:
        import capo_medialive.types.automatic_input_failover_settings

        out["automatic_input_failover_settings"] = (
            capo_medialive.types.automatic_input_failover_settings._deserialize_json(
                data["automaticInputFailoverSettings"]
            )
        )
    if data.get("inputAttachmentName") is not None:
        out["input_attachment_name"] = data["inputAttachmentName"]
    if data.get("inputId") is not None:
        out["input_id"] = data["inputId"]
    if data.get("inputSettings") is not None:
        import capo_medialive.types.input_settings

        out["input_settings"] = capo_medialive.types.input_settings._deserialize_json(
            data["inputSettings"]
        )
    if data.get("logicalInterfaceNames") is not None:
        import capo_medialive.types.__list_of__string

        out["logical_interface_names"] = (
            capo_medialive.types.__list_of__string._deserialize_json(
                data["logicalInterfaceNames"]
            )
        )
    return out
