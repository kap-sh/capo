"""Generated from Smithy shape ``com.amazonaws.organizations#Handshakes``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_organizations.types.handshake

Handshakes: TypeAlias = list["capo_organizations.types.handshake.Handshake"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Handshakes:
    import capo_organizations.types.handshake

    out: Handshakes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_organizations.types.handshake._deserialize_aws_json_1_1(item))
    return out


def _redact_sensitive(value: Handshakes) -> list[Any]:
    import capo_organizations.types.handshake

    return [
        capo_organizations.types.handshake._redact_sensitive(item) for item in value
    ]
