"""Generated from Smithy shape ``com.amazonaws.amplifygen3#S3Configuration``."""

from typing_extensions import TypedDict


class S3Configuration(TypedDict, closed=True):
    bucket_arn: "str"
    """<p>The Amazon Resource Name (ARN) of the Amazon S3 bucket.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: S3Configuration) -> dict:
    out: dict = {}
    out["BucketArn"] = value["bucket_arn"]
    return out


def _deserialize_json(data: dict) -> S3Configuration:
    out: S3Configuration = {}  # type: ignore[typeddict-item]
    if data.get("BucketArn") is not None:
        out["bucket_arn"] = data["BucketArn"]
    else:
        out["bucket_arn"] = ""
    return out
