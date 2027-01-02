"""Generated from Smithy shape ``com.amazonaws.iot#AuditNotificationTargetConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.audit_notification_target
    import capo_iot.types.audit_notification_type

AuditNotificationTargetConfigurations: TypeAlias = dict[
    "capo_iot.types.audit_notification_type.AuditNotificationType",
    "capo_iot.types.audit_notification_target.AuditNotificationTarget",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: AuditNotificationTargetConfigurations) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_iot.types.audit_notification_target
        import capo_iot.types.audit_notification_type

        out[capo_iot.types.audit_notification_type._serialize_json(key)] = (
            capo_iot.types.audit_notification_target._serialize_json(value)
        )
    return out


def _deserialize_json(data: dict) -> AuditNotificationTargetConfigurations:
    out: AuditNotificationTargetConfigurations = {}
    for key, value in data.items():
        import capo_iot.types.audit_notification_type

        if value is None:
            continue
        import capo_iot.types.audit_notification_target

        out[capo_iot.types.audit_notification_type._deserialize_json(key)] = (
            capo_iot.types.audit_notification_target._deserialize_json(value)
        )
    return out
