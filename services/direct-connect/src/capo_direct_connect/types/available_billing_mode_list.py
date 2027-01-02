"""Generated from Smithy shape ``com.amazonaws.directconnect#AvailableBillingModeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_direct_connect.types.available_billing_mode

AvailableBillingModeList: TypeAlias = list[
    "capo_direct_connect.types.available_billing_mode.AvailableBillingMode"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AvailableBillingModeList:
    import capo_direct_connect.types.available_billing_mode

    out: AvailableBillingModeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_direct_connect.types.available_billing_mode._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AvailableBillingModeList:
    import capo_direct_connect.types.available_billing_mode

    out: AvailableBillingModeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_direct_connect.types.available_billing_mode._deserialize_cbor(item)
        )
    return out
