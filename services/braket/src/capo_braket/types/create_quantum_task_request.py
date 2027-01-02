"""Generated from Smithy shape ``com.amazonaws.braket#CreateQuantumTaskRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_braket.types.associations
    import capo_braket.types.device_arn
    import capo_braket.types.experimental_capabilities
    import capo_braket.types.job_token
    import capo_braket.types.json_value
    import capo_braket.types.string64
    import capo_braket.types.tags_map


class CreateQuantumTaskRequest(TypedDict, closed=True):
    client_token: "capo_braket.types.string64.String64"
    """<p>The client token associated with the request.</p>"""
    device_arn: "capo_braket.types.device_arn.DeviceArn"
    """<p>The ARN of the device to run the quantum task on.</p>"""
    device_parameters: NotRequired["capo_braket.types.json_value.JsonValue"]
    """<p>The parameters for the device to run the quantum task on.</p>"""
    shots: "int"
    """<p>The number of shots to use for the quantum task.</p>"""
    output_s3_bucket: "str"
    """<p>The S3 bucket to store quantum task result files in.</p>"""
    output_s3_key_prefix: "str"
    r"""<p>The key prefix for the location in the S3 bucket to store quantum task results in. For example, <code>results/</code>. Must not contain path traversal sequences such as <code>../</code> or <code>./</code>. The following characters are not valid in the key prefix:</p> <ul> <li> <p>Braces (<code>{</code> or <code>}</code>)</p> </li> <li> <p>Brackets (<code>[</code> or <code>]</code>)</p> </li> <li> <p>Less than or greater than sign (<code>&lt;</code> or <code>&gt;</code>)</p> </li> <li> <p>Backslash (<code>\</code>)</p> </li> <li> <p>Vertical bar or pipe (<code>|</code>)</p> </li> <li> <p>Caret or circumflex (<code>^</code>)</p> </li> <li> <p>Tilde (<code>~</code>)</p> </li> <li> <p>Grave accent or backtick (<code>`</code>)</p> </li> <li> <p>Percent character (<code>%</code>)</p> </li> <li> <p>Pound sign (<code>#</code>)</p> </li> <li> <p>Quotation mark (<code>"</code>)</p> </li> <li> <p>Non-printable ASCII characters (128–255 decimal characters)</p> </li> </ul>"""
    action: "capo_braket.types.json_value.JsonValue"
    """<p>The action associated with the quantum task.</p>"""
    tags: NotRequired["capo_braket.types.tags_map.TagsMap"]
    """<p>Tags to be added to the quantum task you're creating.</p>"""
    job_token: NotRequired["capo_braket.types.job_token.JobToken"]
    """<p>The token for an Amazon Braket hybrid job that associates it with the quantum task.</p>"""
    associations: NotRequired["capo_braket.types.associations.Associations"]
    """<p>The list of Amazon Braket resources associated with the quantum task.</p>"""
    experimental_capabilities: NotRequired[
        "capo_braket.types.experimental_capabilities.ExperimentalCapabilities"
    ]
    """<p>Enable experimental capabilities for the quantum task.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateQuantumTaskRequest) -> dict:
    out: dict = {}
    out["clientToken"] = value["client_token"]
    out["deviceArn"] = value["device_arn"]
    if "device_parameters" in value:
        out["deviceParameters"] = value["device_parameters"]
    out["shots"] = value["shots"]
    out["outputS3Bucket"] = value["output_s3_bucket"]
    out["outputS3KeyPrefix"] = value["output_s3_key_prefix"]
    out["action"] = value["action"]
    if "tags" in value:
        import capo_braket.types.tags_map

        out["tags"] = capo_braket.types.tags_map._serialize_json(value["tags"])
    if "job_token" in value:
        out["jobToken"] = value["job_token"]
    if "associations" in value:
        import capo_braket.types.associations

        out["associations"] = capo_braket.types.associations._serialize_json(
            value["associations"]
        )
    if "experimental_capabilities" in value:
        import capo_braket.types.experimental_capabilities

        out["experimentalCapabilities"] = (
            capo_braket.types.experimental_capabilities._serialize_json(
                value["experimental_capabilities"]
            )
        )
    return out
