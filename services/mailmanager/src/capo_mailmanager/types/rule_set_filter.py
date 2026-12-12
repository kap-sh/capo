"""Generated from Smithy shape ``com.amazonaws.mailmanager#RuleSetFilter``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mailmanager.types.rule_set_filter_key
    import capo_mailmanager.types.rule_set_filter_value

RuleSetFilter: TypeAlias = dict[
    "capo_mailmanager.types.rule_set_filter_key.RuleSetFilterKey",
    "capo_mailmanager.types.rule_set_filter_value.RuleSetFilterValue",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(input_to_serialize: RuleSetFilter) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_mailmanager.types.rule_set_filter_key

        out[capo_mailmanager.types.rule_set_filter_key.serialize_aws_json_1_0(key)] = (
            value
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> RuleSetFilter:
    out: RuleSetFilter = {}
    for key, value in data.items():
        import capo_mailmanager.types.rule_set_filter_key

        if value is None:
            continue
        out[
            capo_mailmanager.types.rule_set_filter_key.deserialize_aws_json_1_0(key)
        ] = value
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(input_to_serialize: RuleSetFilter) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_mailmanager.types.rule_set_filter_key

        out[capo_mailmanager.types.rule_set_filter_key.serialize_cbor(key)] = value
    return out


def deserialize_cbor(data: dict) -> RuleSetFilter:
    out: RuleSetFilter = {}
    for key, value in data.items():
        import capo_mailmanager.types.rule_set_filter_key

        if value is None:
            continue
        out[capo_mailmanager.types.rule_set_filter_key.deserialize_cbor(key)] = value
    return out
