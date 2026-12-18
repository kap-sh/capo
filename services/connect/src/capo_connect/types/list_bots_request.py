"""Generated from Smithy shape ``com.amazonaws.connect#ListBotsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.instance_id
    import capo_connect.types.lex_version
    import capo_connect.types.max_result25
    import capo_connect.types.next_token


class ListBotsRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results.</p>"""
    max_results: NotRequired["capo_connect.types.max_result25.MaxResult25"]
    """<p>The maximum number of results to return per page.</p>"""
    lex_version: "capo_connect.types.lex_version.LexVersion"
    """<p>The version of Amazon Lex or Amazon Lex V2.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListBotsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListBotsRequest:
    out: ListBotsRequest = {}  # type: ignore[typeddict-item]
    if data.get("InstanceId") is not None:
        out["instance_id"] = data["InstanceId"]
    else:
        out["instance_id"] = ""
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("LexVersion") is not None:
        import capo_connect.types.lex_version

        out["lex_version"] = capo_connect.types.lex_version.deserialize_json(
            data["LexVersion"]
        )
    else:
        import typing

        out["lex_version"] = typing.cast(
            "capo_connect.types.lex_version.LexVersion", ""
        )
    return out
