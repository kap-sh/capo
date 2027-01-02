"""Generated from Smithy shape ``com.amazonaws.glue#DescribeEntityResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.fields_list
    import capo_glue.types.next_token


class DescribeEntityResponse(TypedDict, closed=True):
    fields: NotRequired["capo_glue.types.fields_list.FieldsList"]
    """<p>Describes the fields for that connector entity. This is the list of <code>Field</code> objects. <code>Field</code> is very similar to column in a database. The <code>Field</code> object has information about different properties associated with fields in the connector.</p>"""
    next_token: NotRequired["capo_glue.types.next_token.NextToken"]
    """<p>A continuation token, present if the current segment is not the last.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeEntityResponse:
    out: DescribeEntityResponse = {}  # type: ignore[typeddict-item]
    if data.get("Fields") is not None:
        import capo_glue.types.fields_list

        out["fields"] = capo_glue.types.fields_list._deserialize_aws_json_1_1(
            data["Fields"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
