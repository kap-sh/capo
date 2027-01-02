"""Generated from Smithy shape ``com.amazonaws.b2bi#StartTransformerJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_b2bi.types.s3_location
    import capo_b2bi.types.transformer_id


class StartTransformerJobRequest(TypedDict, closed=True):
    input_file: "capo_b2bi.types.s3_location.S3Location"
    """<p>Specifies the location of the input file for the transformation. The location consists of an Amazon S3 bucket and prefix.</p>"""
    output_location: "capo_b2bi.types.s3_location.S3Location"
    """<p>Specifies the location of the output file for the transformation. The location consists of an Amazon S3 bucket and prefix.</p>"""
    transformer_id: "capo_b2bi.types.transformer_id.TransformerId"
    """<p>Specifies the system-assigned unique identifier for the transformer.</p>"""
    client_token: NotRequired["str"]
    """<p>Reserved for future use.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: StartTransformerJobRequest) -> dict:
    out: dict = {}
    import capo_b2bi.types.s3_location

    out["inputFile"] = capo_b2bi.types.s3_location._serialize_aws_json_1_0(
        value["input_file"]
    )
    import capo_b2bi.types.s3_location

    out["outputLocation"] = capo_b2bi.types.s3_location._serialize_aws_json_1_0(
        value["output_location"]
    )
    out["transformerId"] = value["transformer_id"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out
