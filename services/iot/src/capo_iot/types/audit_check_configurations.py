"""Generated from Smithy shape ``com.amazonaws.iot#AuditCheckConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.audit_check_configuration
    import capo_iot.types.audit_check_name

AuditCheckConfigurations: TypeAlias = dict[
    "capo_iot.types.audit_check_name.AuditCheckName",
    "capo_iot.types.audit_check_configuration.AuditCheckConfiguration",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: AuditCheckConfigurations) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_iot.types.audit_check_configuration

        out[key] = capo_iot.types.audit_check_configuration._serialize_json(value)
    return out


def _deserialize_json(data: dict) -> AuditCheckConfigurations:
    out: AuditCheckConfigurations = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_iot.types.audit_check_configuration

        out[key] = capo_iot.types.audit_check_configuration._deserialize_json(value)
    return out
