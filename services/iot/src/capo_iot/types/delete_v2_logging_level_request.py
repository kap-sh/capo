"""Generated from Smithy shape ``com.amazonaws.iot#DeleteV2LoggingLevelRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.log_target_name
    import capo_iot.types.log_target_type


class DeleteV2LoggingLevelRequest(TypedDict, closed=True):
    target_type: "capo_iot.types.log_target_type.LogTargetType"
    """<p>The type of resource for which you are configuring logging. Must be <code>DEFAULT</code>, <code>THING_GROUP</code>, <code>CLIENT_ID</code>, <code>SOURCE_IP</code>, or <code>PRINCIPAL_ID</code>.</p>"""
    target_name: "capo_iot.types.log_target_name.LogTargetName"
    """<p>The name of the resource for which you are configuring logging.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteV2LoggingLevelRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteV2LoggingLevelRequest:
    out: DeleteV2LoggingLevelRequest = {}  # type: ignore[typeddict-item]
    if data.get("targetType") is not None:
        import capo_iot.types.log_target_type

        out["target_type"] = capo_iot.types.log_target_type.deserialize_json(
            data["targetType"]
        )
    else:
        import typing

        out["target_type"] = typing.cast(
            "capo_iot.types.log_target_type.LogTargetType", ""
        )
    if data.get("targetName") is not None:
        out["target_name"] = data["targetName"]
    else:
        out["target_name"] = ""
    return out
