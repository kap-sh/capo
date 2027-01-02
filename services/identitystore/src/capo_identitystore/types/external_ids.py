"""Generated from Smithy shape ``com.amazonaws.identitystore#ExternalIds``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_identitystore.types.external_id

ExternalIds: TypeAlias = list["capo_identitystore.types.external_id.ExternalId"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ExternalIds:
    import capo_identitystore.types.external_id

    out: ExternalIds = []
    for item in data:
        if item is None:
            continue
        out.append(capo_identitystore.types.external_id._deserialize_aws_json_1_1(item))
    return out


def _redact_sensitive(value: ExternalIds) -> list[Any]:
    import capo_identitystore.types.external_id

    return [
        capo_identitystore.types.external_id._redact_sensitive(item) for item in value
    ]
