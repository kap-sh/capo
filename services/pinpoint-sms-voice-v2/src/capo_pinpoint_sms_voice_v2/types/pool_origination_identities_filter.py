"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#PoolOriginationIdentitiesFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.filter_value_list
    import capo_pinpoint_sms_voice_v2.types.pool_origination_identities_filter_name


class PoolOriginationIdentitiesFilter(TypedDict, closed=True):
    name: "capo_pinpoint_sms_voice_v2.types.pool_origination_identities_filter_name.PoolOriginationIdentitiesFilterName"
    """<p>The name of the attribute to filter on.</p>"""
    values: "capo_pinpoint_sms_voice_v2.types.filter_value_list.FilterValueList"
    """<p>An array values to filter for.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: PoolOriginationIdentitiesFilter) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    import capo_pinpoint_sms_voice_v2.types.filter_value_list

    out["Values"] = (
        capo_pinpoint_sms_voice_v2.types.filter_value_list._serialize_aws_json_1_0(
            value["values"]
        )
    )
    return out
