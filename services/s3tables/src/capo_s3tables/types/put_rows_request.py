"""Generated from Smithy shape ``com.amazonaws.s3tables#PutRowsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.channel_id
    import capo_s3tables.types.checksum_algorithm
    import capo_s3tables.types.payload_format
    import capo_s3tables.types.table_arn


class PutRowsRequest(TypedDict, closed=True):
    table_arn: "capo_s3tables.types.table_arn.TableARN"
    """<p>The Amazon Resource Name (ARN) of the table to write rows to.</p>"""
    channel_id: NotRequired["capo_s3tables.types.channel_id.ChannelId"]
    """<p>The identifier of the channel to write rows to. If you don't specify a channel, the operation uses <code>default</code>. Only <code>default</code> is supported.</p>"""
    payload: "bytes"
    """<p>The rows to write, encoded in the format that you specify in <code>payloadFormat</code>. The maximum payload size is 50 MiB (52,428,800 bytes), and the maximum number of rows is 100,000.</p>"""
    payload_format: "capo_s3tables.types.payload_format.PayloadFormat"
    """<p>Specifies the format of the rows in <code>payload</code>. The following values are valid:</p> <ul> <li> <p> <code>JSON</code> – Newline-delimited JSON: each row is one JSON object on its own line.</p> </li> <li> <p> <code>AVRO</code> – Apache Avro data in the Object Container File (OCF) format. Other Avro encodings, such as single-object encoding or Avro data without the container, aren't accepted. Each field of the writer schema must match a column of the table.</p> </li> </ul>"""
    checksum_algorithm: NotRequired[
        "capo_s3tables.types.checksum_algorithm.ChecksumAlgorithm"
    ]
    """<p>(Optional) The algorithm to use to calculate the checksum of the payload. Each <code>PutRows</code> request must include a payload checksum. If you use an AWS SDK, the SDK calculates the checksum for you. If the checksum doesn't match the payload, the request fails with a <code>BadRequestException</code> error.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PutRowsRequest) -> dict:
    out: dict = {}
    import capo_s3tables.types._prelude.blob

    out["payload"] = capo_s3tables.types._prelude.blob.serialize_json(value["payload"])
    return out


def deserialize_json(data: dict) -> PutRowsRequest:
    out: PutRowsRequest = {}  # type: ignore[typeddict-item]
    if data.get("tableARN") is not None:
        out["table_arn"] = data["tableARN"]
    else:
        out["table_arn"] = ""
    if data.get("channelId") is not None:
        out["channel_id"] = data["channelId"]
    if data.get("payload") is not None:
        import capo_s3tables.types._prelude.blob

        out["payload"] = capo_s3tables.types._prelude.blob.deserialize_json(
            data["payload"]
        )
    else:
        out["payload"] = b""
    return out
