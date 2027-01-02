"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#Bucket``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.bucket_value_list


class Bucket(TypedDict, closed=True):
    values: "capo_partnercentral_selling.types.bucket_value_list.BucketValueList"
    """<p>The field value that defines this group.</p>"""
    count: "int"
    """<p>The number of customer accounts in this group.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> Bucket:
    out: Bucket = {}  # type: ignore[typeddict-item]
    if data.get("Values") is not None:
        import capo_partnercentral_selling.types.bucket_value_list

        out["values"] = (
            capo_partnercentral_selling.types.bucket_value_list._deserialize_aws_json_1_0(
                data["Values"]
            )
        )
    else:
        out["values"] = []
    if data.get("Count") is not None:
        out["count"] = data["Count"]
    else:
        out["count"] = 0
    return out
