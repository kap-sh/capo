"""Generated from Smithy shape ``com.amazonaws.s3files#ExpirationDataRuleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_s3files.types.expiration_data_rule

ExpirationDataRuleList: TypeAlias = list[
    "capo_s3files.types.expiration_data_rule.ExpirationDataRule"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ExpirationDataRuleList) -> list:
    import capo_s3files.types.expiration_data_rule

    out: list = []
    for item in value:
        out.append(capo_s3files.types.expiration_data_rule._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ExpirationDataRuleList:
    import capo_s3files.types.expiration_data_rule

    out: ExpirationDataRuleList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_s3files.types.expiration_data_rule._deserialize_json(item))
    return out
