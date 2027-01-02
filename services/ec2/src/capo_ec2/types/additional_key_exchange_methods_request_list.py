"""Generated from Smithy shape ``com.amazonaws.ec2#AdditionalKeyExchangeMethodsRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.additional_key_exchange_methods_request_list_value

AdditionalKeyExchangeMethodsRequestList: TypeAlias = list[
    "capo_ec2.types.additional_key_exchange_methods_request_list_value.AdditionalKeyExchangeMethodsRequestListValue"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: AdditionalKeyExchangeMethodsRequestList,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.additional_key_exchange_methods_request_list_value

        capo_ec2.types.additional_key_exchange_methods_request_list_value._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
