"""Generated from Smithy shape ``com.amazonaws.connect#DescribeVocabularyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.instance_id
    import capo_connect.types.vocabulary_id


class DescribeVocabularyRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    vocabulary_id: "capo_connect.types.vocabulary_id.VocabularyId"
    """<p>The identifier of the custom vocabulary.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeVocabularyRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeVocabularyRequest:
    out: DescribeVocabularyRequest = {}  # type: ignore[typeddict-item]
    if data.get("InstanceId") is not None:
        out["instance_id"] = data["InstanceId"]
    else:
        out["instance_id"] = ""
    if data.get("VocabularyId") is not None:
        out["vocabulary_id"] = data["VocabularyId"]
    else:
        out["vocabulary_id"] = ""
    return out
