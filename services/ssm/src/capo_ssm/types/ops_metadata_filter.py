"""Generated from Smithy shape ``com.amazonaws.ssm#OpsMetadataFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.ops_metadata_filter_key
    import capo_ssm.types.ops_metadata_filter_value_list


class OpsMetadataFilter(TypedDict, closed=True):
    key: "capo_ssm.types.ops_metadata_filter_key.OpsMetadataFilterKey"
    """<p>A filter key.</p>"""
    values: "capo_ssm.types.ops_metadata_filter_value_list.OpsMetadataFilterValueList"
    """<p>A filter value.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OpsMetadataFilter) -> dict:
    out: dict = {}
    out["Key"] = value["key"]
    import capo_ssm.types.ops_metadata_filter_value_list

    out["Values"] = (
        capo_ssm.types.ops_metadata_filter_value_list._serialize_aws_json_1_1(
            value["values"]
        )
    )
    return out
