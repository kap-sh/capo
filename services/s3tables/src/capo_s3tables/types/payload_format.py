"""Generated from Smithy shape ``com.amazonaws.s3tables#PayloadFormat``."""

from typing import Literal, TypeAlias, cast

"""<p>Specifies the format of the rows in a <code>PutRows</code> payload. The following values are possible:</p> <ul> <li> <p> <code>JSON</code> – Newline-delimited JSON: each row is one JSON object on its own line.</p> </li> <li> <p> <code>AVRO</code> – Apache Avro data in the Object Container File (OCF) format. Other Avro encodings, such as single-object encoding or Avro data without the container, aren't accepted. Each field of the writer schema must match a column of the table.</p> </li> </ul>"""
PayloadFormat: TypeAlias = Literal[
    "JSON",
    "AVRO",
]


# --- restJson1 ser/de ---
def serialize_json(value: PayloadFormat) -> str:
    return value


def deserialize_json(data: str) -> PayloadFormat:
    return cast(PayloadFormat, data)
