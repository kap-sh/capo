"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#CdnIdentifierSecretArns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediapackagev2.types.cdn_identifier_secret_arn

CdnIdentifierSecretArns: TypeAlias = list[
    "capo_mediapackagev2.types.cdn_identifier_secret_arn.CdnIdentifierSecretArn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CdnIdentifierSecretArns) -> list:
    return list(value)


def _deserialize_json(data: list) -> CdnIdentifierSecretArns:
    return [item for item in data if item is not None]
