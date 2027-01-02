"""Generated from Smithy shape ``com.amazonaws.elastictranscoder#Job``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_transcoder.types.id
    import capo_elastic_transcoder.types.job_input
    import capo_elastic_transcoder.types.job_inputs
    import capo_elastic_transcoder.types.job_output
    import capo_elastic_transcoder.types.job_outputs
    import capo_elastic_transcoder.types.job_status
    import capo_elastic_transcoder.types.key
    import capo_elastic_transcoder.types.playlists
    import capo_elastic_transcoder.types.string
    import capo_elastic_transcoder.types.timing
    import capo_elastic_transcoder.types.user_metadata


class Job(TypedDict, closed=True):
    id: NotRequired["capo_elastic_transcoder.types.id.Id"]
    """<p>The identifier that Elastic Transcoder assigned to the job. You use this value to get settings for the job or to delete the job.</p>"""
    arn: NotRequired["capo_elastic_transcoder.types.string.String"]
    """<p>The Amazon Resource Name (ARN) for the job.</p>"""
    pipeline_id: NotRequired["capo_elastic_transcoder.types.id.Id"]
    """<p> The <code>Id</code> of the pipeline that you want Elastic Transcoder to use for transcoding. The pipeline determines several settings, including the Amazon S3 bucket from which Elastic Transcoder gets the files to transcode and the bucket into which Elastic Transcoder puts the transcoded files. </p>"""
    input: NotRequired["capo_elastic_transcoder.types.job_input.JobInput"]
    """<p>A section of the request or response body that provides information about the file that is being transcoded.</p>"""
    inputs: NotRequired["capo_elastic_transcoder.types.job_inputs.JobInputs"]
    """<p>Information about the files that you're transcoding. If you specified multiple files for this job, Elastic Transcoder stitches the files together to make one output.</p>"""
    output: NotRequired["capo_elastic_transcoder.types.job_output.JobOutput"]
    """<p>If you specified one output for a job, information about that output. If you specified multiple outputs for a job, the Output object lists information about the first output. This duplicates the information that is listed for the first output in the Outputs object.</p> <important> <p>Outputs recommended instead.</p> </important> <p>A section of the request or response body that provides information about the transcoded (target) file. </p>"""
    outputs: NotRequired["capo_elastic_transcoder.types.job_outputs.JobOutputs"]
    """<p>Information about the output files. We recommend that you use the <code>Outputs</code> syntax for all jobs, even when you want Elastic Transcoder to transcode a file into only one format. Do not use both the <code>Outputs</code> and <code>Output</code> syntaxes in the same request. You can create a maximum of 30 outputs per job. </p> <p>If you specify more than one output for a job, Elastic Transcoder creates the files for each output in the order in which you specify them in the job.</p>"""
    output_key_prefix: NotRequired["capo_elastic_transcoder.types.key.Key"]
    """<p>The value, if any, that you want Elastic Transcoder to prepend to the names of all files that this job creates, including output files, thumbnails, and playlists. We recommend that you add a / or some other delimiter to the end of the <code>OutputKeyPrefix</code>.</p>"""
    playlists: NotRequired["capo_elastic_transcoder.types.playlists.Playlists"]
    """<important> <p>Outputs in Fragmented MP4 or MPEG-TS format only.</p> </important> <p>If you specify a preset in <code>PresetId</code> for which the value of <code>Container</code> is fmp4 (Fragmented MP4) or ts (MPEG-TS), <code>Playlists</code> contains information about the master playlists that you want Elastic Transcoder to create.</p> <p>The maximum number of master playlists in a job is 30.</p>"""
    status: NotRequired["capo_elastic_transcoder.types.job_status.JobStatus"]
    """<p> The status of the job: <code>Submitted</code>, <code>Progressing</code>, <code>Complete</code>, <code>Canceled</code>, or <code>Error</code>. </p>"""
    user_metadata: NotRequired[
        "capo_elastic_transcoder.types.user_metadata.UserMetadata"
    ]
    """<p>User-defined metadata that you want to associate with an Elastic Transcoder job. You specify metadata in <code>key/value</code> pairs, and you can add up to 10 <code>key/value</code> pairs per job. Elastic Transcoder does not guarantee that <code>key/value</code> pairs are returned in the same order in which you specify them.</p> <p>Metadata <code>keys</code> and <code>values</code> must use characters from the following list:</p> <ul> <li> <p> <code>0-9</code> </p> </li> <li> <p> <code>A-Z</code> and <code>a-z</code> </p> </li> <li> <p> <code>Space</code> </p> </li> <li> <p>The following symbols: <code>_.:/=+-%@</code> </p> </li> </ul>"""
    timing: NotRequired["capo_elastic_transcoder.types.timing.Timing"]
    """<p>Details about the timing of a job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Job:
    out: Job = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("PipelineId") is not None:
        out["pipeline_id"] = data["PipelineId"]
    if data.get("Input") is not None:
        import capo_elastic_transcoder.types.job_input

        out["input"] = capo_elastic_transcoder.types.job_input._deserialize_json(
            data["Input"]
        )
    if data.get("Inputs") is not None:
        import capo_elastic_transcoder.types.job_inputs

        out["inputs"] = capo_elastic_transcoder.types.job_inputs._deserialize_json(
            data["Inputs"]
        )
    if data.get("Output") is not None:
        import capo_elastic_transcoder.types.job_output

        out["output"] = capo_elastic_transcoder.types.job_output._deserialize_json(
            data["Output"]
        )
    if data.get("Outputs") is not None:
        import capo_elastic_transcoder.types.job_outputs

        out["outputs"] = capo_elastic_transcoder.types.job_outputs._deserialize_json(
            data["Outputs"]
        )
    if data.get("OutputKeyPrefix") is not None:
        out["output_key_prefix"] = data["OutputKeyPrefix"]
    if data.get("Playlists") is not None:
        import capo_elastic_transcoder.types.playlists

        out["playlists"] = capo_elastic_transcoder.types.playlists._deserialize_json(
            data["Playlists"]
        )
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("UserMetadata") is not None:
        import capo_elastic_transcoder.types.user_metadata

        out["user_metadata"] = (
            capo_elastic_transcoder.types.user_metadata._deserialize_json(
                data["UserMetadata"]
            )
        )
    if data.get("Timing") is not None:
        import capo_elastic_transcoder.types.timing

        out["timing"] = capo_elastic_transcoder.types.timing._deserialize_json(
            data["Timing"]
        )
    return out
