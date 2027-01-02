"""Generated from Smithy shape ``com.amazonaws.kinesis#ListShardsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis.types.next_token
    import capo_kinesis.types.shard_list


class ListShardsOutput(TypedDict, closed=True):
    shards: NotRequired["capo_kinesis.types.shard_list.ShardList"]
    """<p>An array of JSON objects. Each object represents one shard and specifies the IDs of the shard, the shard's parent, and the shard that's adjacent to the shard's parent. Each object also contains the starting and ending hash keys and the starting and ending sequence numbers for the shard.</p>"""
    next_token: NotRequired["capo_kinesis.types.next_token.NextToken"]
    """<p>When the number of shards in the data stream is greater than the default value for the <code>MaxResults</code> parameter, or if you explicitly specify a value for <code>MaxResults</code> that is less than the number of shards in the data stream, the response includes a pagination token named <code>NextToken</code>. You can specify this <code>NextToken</code> value in a subsequent call to <code>ListShards</code> to list the next set of shards. For more information about the use of this pagination token when calling the <code>ListShards</code> operation, see <a>ListShardsInput$NextToken</a>.</p> <important> <p>Tokens expire after 300 seconds. When you obtain a value for <code>NextToken</code> in the response to a call to <code>ListShards</code>, you have 300 seconds to use that value. If you specify an expired token in a call to <code>ListShards</code>, you get <code>ExpiredNextTokenException</code>.</p> </important>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListShardsOutput:
    out: ListShardsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Shards") is not None:
        import capo_kinesis.types.shard_list

        out["shards"] = capo_kinesis.types.shard_list._deserialize_aws_json_1_1(
            data["Shards"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
