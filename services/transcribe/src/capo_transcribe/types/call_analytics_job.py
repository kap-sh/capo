"""Generated from Smithy shape ``com.amazonaws.transcribe#CallAnalyticsJob``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe.types.call_analytics_job_details
    import capo_transcribe.types.call_analytics_job_name
    import capo_transcribe.types.call_analytics_job_settings
    import capo_transcribe.types.call_analytics_job_status
    import capo_transcribe.types.channel_definitions
    import capo_transcribe.types.data_access_role_arn
    import capo_transcribe.types.date_time
    import capo_transcribe.types.failure_reason
    import capo_transcribe.types.identified_language_score
    import capo_transcribe.types.language_code
    import capo_transcribe.types.media
    import capo_transcribe.types.media_format
    import capo_transcribe.types.media_sample_rate_hertz
    import capo_transcribe.types.tag_list
    import capo_transcribe.types.transcript


class CallAnalyticsJob(TypedDict, closed=True):
    call_analytics_job_name: NotRequired[
        "capo_transcribe.types.call_analytics_job_name.CallAnalyticsJobName"
    ]
    """<p>The name of the Call Analytics job. Job names are case sensitive and must be unique within an Amazon Web Services account.</p>"""
    call_analytics_job_status: NotRequired[
        "capo_transcribe.types.call_analytics_job_status.CallAnalyticsJobStatus"
    ]
    """<p>Provides the status of the specified Call Analytics job.</p> <p>If the status is <code>COMPLETED</code>, the job is finished and you can find the results at the location specified in <code>TranscriptFileUri</code> (or <code>RedactedTranscriptFileUri</code>, if you requested transcript redaction). If the status is <code>FAILED</code>, <code>FailureReason</code> provides details on why your transcription job failed.</p>"""
    call_analytics_job_details: NotRequired[
        "capo_transcribe.types.call_analytics_job_details.CallAnalyticsJobDetails"
    ]
    """<p>Provides detailed information about a call analytics job, including information about skipped analytics features.</p>"""
    language_code: NotRequired["capo_transcribe.types.language_code.LanguageCode"]
    """<p>The language code used to create your Call Analytics job. For a list of supported languages and their associated language codes, refer to the <a href="https://docs.aws.amazon.com/transcribe/latest/dg/supported-languages.html">Supported languages</a> table.</p> <p>If you do not know the language spoken in your media file, you can omit this field and let Amazon Transcribe automatically identify the language of your media. To improve the accuracy of language identification, you can include several language codes and Amazon Transcribe chooses the closest match for your transcription.</p>"""
    media_sample_rate_hertz: NotRequired[
        "capo_transcribe.types.media_sample_rate_hertz.MediaSampleRateHertz"
    ]
    """<p>The sample rate, in hertz, of the audio track in your input media file.</p>"""
    media_format: NotRequired["capo_transcribe.types.media_format.MediaFormat"]
    """<p>The format of the input media file.</p>"""
    media: NotRequired["capo_transcribe.types.media.Media"]
    """<p>Provides the Amazon S3 location of the media file you used in your Call Analytics request.</p>"""
    transcript: NotRequired["capo_transcribe.types.transcript.Transcript"]
    start_time: NotRequired["capo_transcribe.types.date_time.DateTime"]
    """<p>The date and time the specified Call Analytics job began processing.</p> <p>Timestamps are in the format <code>YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC</code>. For example, <code>2022-05-04T12:32:58.789000-07:00</code> represents a transcription job that started processing at 12:32 PM UTC-7 on May 4, 2022.</p>"""
    creation_time: NotRequired["capo_transcribe.types.date_time.DateTime"]
    """<p>The date and time the specified Call Analytics job request was made.</p> <p>Timestamps are in the format <code>YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC</code>. For example, <code>2022-05-04T12:32:58.761000-07:00</code> represents a transcription job that started processing at 12:32 PM UTC-7 on May 4, 2022.</p>"""
    completion_time: NotRequired["capo_transcribe.types.date_time.DateTime"]
    """<p>The date and time the specified Call Analytics job finished processing.</p> <p>Timestamps are in the format <code>YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC</code>. For example, <code>2022-05-04T12:33:13.922000-07:00</code> represents a transcription job that started processing at 12:33 PM UTC-7 on May 4, 2022.</p>"""
    failure_reason: NotRequired["capo_transcribe.types.failure_reason.FailureReason"]
    """<p>If <code>CallAnalyticsJobStatus</code> is <code>FAILED</code>, <code>FailureReason</code> contains information about why the Call Analytics job request failed.</p> <p>The <code>FailureReason</code> field contains one of the following values:</p> <ul> <li> <p> <code>Unsupported media format</code>.</p> <p>The media format specified in <code>MediaFormat</code> isn't valid. Refer to refer to the <code>MediaFormat</code> parameter for a list of supported formats.</p> </li> <li> <p> <code>The media format provided does not match the detected media format</code>.</p> <p>The media format specified in <code>MediaFormat</code> doesn't match the format of the input file. Check the media format of your media file and correct the specified value.</p> </li> <li> <p> <code>Invalid sample rate for audio file</code>.</p> <p>The sample rate specified in <code>MediaSampleRateHertz</code> isn't valid. The sample rate must be between 8,000 and 48,000 hertz.</p> </li> <li> <p> <code>The sample rate provided does not match the detected sample rate</code>.</p> <p>The sample rate specified in <code>MediaSampleRateHertz</code> doesn't match the sample rate detected in your input media file. Check the sample rate of your media file and correct the specified value.</p> </li> <li> <p> <code>Invalid file size: file size too large</code>.</p> <p>The size of your media file is larger than what Amazon Transcribe can process. For more information, refer to <a href="https://docs.aws.amazon.com/general/latest/gr/transcribe.html#limits-amazon-transcribe">Service quotas</a>.</p> </li> <li> <p> <code>Invalid number of channels: number of channels too large</code>.</p> <p>Your audio contains more channels than Amazon Transcribe is able to process. For more information, refer to <a href="https://docs.aws.amazon.com/general/latest/gr/transcribe.html#limits-amazon-transcribe">Service quotas</a>.</p> </li> </ul>"""
    data_access_role_arn: NotRequired[
        "capo_transcribe.types.data_access_role_arn.DataAccessRoleArn"
    ]
    """<p>The Amazon Resource Name (ARN) you included in your request.</p>"""
    identified_language_score: NotRequired[
        "capo_transcribe.types.identified_language_score.IdentifiedLanguageScore"
    ]
    """<p>The confidence score associated with the language identified in your media file.</p> <p>Confidence scores are values between 0 and 1; a larger value indicates a higher probability that the identified language correctly matches the language spoken in your media.</p>"""
    settings: NotRequired[
        "capo_transcribe.types.call_analytics_job_settings.CallAnalyticsJobSettings"
    ]
    """<p>Provides information on any additional settings that were included in your request. Additional settings include content redaction and language identification settings.</p>"""
    channel_definitions: NotRequired[
        "capo_transcribe.types.channel_definitions.ChannelDefinitions"
    ]
    """<p>Indicates which speaker is on which channel.</p>"""
    tags: NotRequired["capo_transcribe.types.tag_list.TagList"]
    """<p>The tags, each in the form of a key:value pair, assigned to the specified call analytics job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CallAnalyticsJob:
    out: CallAnalyticsJob = {}  # type: ignore[typeddict-item]
    if data.get("CallAnalyticsJobName") is not None:
        out["call_analytics_job_name"] = data["CallAnalyticsJobName"]
    if data.get("CallAnalyticsJobStatus") is not None:
        import capo_transcribe.types.call_analytics_job_status

        out["call_analytics_job_status"] = (
            capo_transcribe.types.call_analytics_job_status._deserialize_aws_json_1_1(
                data["CallAnalyticsJobStatus"]
            )
        )
    if data.get("CallAnalyticsJobDetails") is not None:
        import capo_transcribe.types.call_analytics_job_details

        out["call_analytics_job_details"] = (
            capo_transcribe.types.call_analytics_job_details._deserialize_aws_json_1_1(
                data["CallAnalyticsJobDetails"]
            )
        )
    if data.get("LanguageCode") is not None:
        import capo_transcribe.types.language_code

        out["language_code"] = (
            capo_transcribe.types.language_code._deserialize_aws_json_1_1(
                data["LanguageCode"]
            )
        )
    if data.get("MediaSampleRateHertz") is not None:
        out["media_sample_rate_hertz"] = data["MediaSampleRateHertz"]
    if data.get("MediaFormat") is not None:
        import capo_transcribe.types.media_format

        out["media_format"] = (
            capo_transcribe.types.media_format._deserialize_aws_json_1_1(
                data["MediaFormat"]
            )
        )
    if data.get("Media") is not None:
        import capo_transcribe.types.media

        out["media"] = capo_transcribe.types.media._deserialize_aws_json_1_1(
            data["Media"]
        )
    if data.get("Transcript") is not None:
        import capo_transcribe.types.transcript

        out["transcript"] = capo_transcribe.types.transcript._deserialize_aws_json_1_1(
            data["Transcript"]
        )
    if data.get("StartTime") is not None:
        import capo_transcribe.types.date_time

        out["start_time"] = capo_transcribe.types.date_time._deserialize_aws_json_1_1(
            data["StartTime"]
        )
    if data.get("CreationTime") is not None:
        import capo_transcribe.types.date_time

        out["creation_time"] = (
            capo_transcribe.types.date_time._deserialize_aws_json_1_1(
                data["CreationTime"]
            )
        )
    if data.get("CompletionTime") is not None:
        import capo_transcribe.types.date_time

        out["completion_time"] = (
            capo_transcribe.types.date_time._deserialize_aws_json_1_1(
                data["CompletionTime"]
            )
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    if data.get("DataAccessRoleArn") is not None:
        out["data_access_role_arn"] = data["DataAccessRoleArn"]
    if data.get("IdentifiedLanguageScore") is not None:
        out["identified_language_score"] = float(data["IdentifiedLanguageScore"])
    if data.get("Settings") is not None:
        import capo_transcribe.types.call_analytics_job_settings

        out["settings"] = (
            capo_transcribe.types.call_analytics_job_settings._deserialize_aws_json_1_1(
                data["Settings"]
            )
        )
    if data.get("ChannelDefinitions") is not None:
        import capo_transcribe.types.channel_definitions

        out["channel_definitions"] = (
            capo_transcribe.types.channel_definitions._deserialize_aws_json_1_1(
                data["ChannelDefinitions"]
            )
        )
    if data.get("Tags") is not None:
        import capo_transcribe.types.tag_list

        out["tags"] = capo_transcribe.types.tag_list._deserialize_aws_json_1_1(
            data["Tags"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CallAnalyticsJob:
    out: CallAnalyticsJob = {}  # type: ignore[typeddict-item]
    if data.get("CallAnalyticsJobName") is not None:
        out["call_analytics_job_name"] = data["CallAnalyticsJobName"]
    if data.get("CallAnalyticsJobStatus") is not None:
        import capo_transcribe.types.call_analytics_job_status

        out["call_analytics_job_status"] = (
            capo_transcribe.types.call_analytics_job_status._deserialize_cbor(
                data["CallAnalyticsJobStatus"]
            )
        )
    if data.get("CallAnalyticsJobDetails") is not None:
        import capo_transcribe.types.call_analytics_job_details

        out["call_analytics_job_details"] = (
            capo_transcribe.types.call_analytics_job_details._deserialize_cbor(
                data["CallAnalyticsJobDetails"]
            )
        )
    if data.get("LanguageCode") is not None:
        import capo_transcribe.types.language_code

        out["language_code"] = capo_transcribe.types.language_code._deserialize_cbor(
            data["LanguageCode"]
        )
    if data.get("MediaSampleRateHertz") is not None:
        out["media_sample_rate_hertz"] = data["MediaSampleRateHertz"]
    if data.get("MediaFormat") is not None:
        import capo_transcribe.types.media_format

        out["media_format"] = capo_transcribe.types.media_format._deserialize_cbor(
            data["MediaFormat"]
        )
    if data.get("Media") is not None:
        import capo_transcribe.types.media

        out["media"] = capo_transcribe.types.media._deserialize_cbor(data["Media"])
    if data.get("Transcript") is not None:
        import capo_transcribe.types.transcript

        out["transcript"] = capo_transcribe.types.transcript._deserialize_cbor(
            data["Transcript"]
        )
    if data.get("StartTime") is not None:
        import capo_transcribe.types.date_time

        out["start_time"] = capo_transcribe.types.date_time._deserialize_cbor(
            data["StartTime"]
        )
    if data.get("CreationTime") is not None:
        import capo_transcribe.types.date_time

        out["creation_time"] = capo_transcribe.types.date_time._deserialize_cbor(
            data["CreationTime"]
        )
    if data.get("CompletionTime") is not None:
        import capo_transcribe.types.date_time

        out["completion_time"] = capo_transcribe.types.date_time._deserialize_cbor(
            data["CompletionTime"]
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    if data.get("DataAccessRoleArn") is not None:
        out["data_access_role_arn"] = data["DataAccessRoleArn"]
    if data.get("IdentifiedLanguageScore") is not None:
        out["identified_language_score"] = float(data["IdentifiedLanguageScore"])
    if data.get("Settings") is not None:
        import capo_transcribe.types.call_analytics_job_settings

        out["settings"] = (
            capo_transcribe.types.call_analytics_job_settings._deserialize_cbor(
                data["Settings"]
            )
        )
    if data.get("ChannelDefinitions") is not None:
        import capo_transcribe.types.channel_definitions

        out["channel_definitions"] = (
            capo_transcribe.types.channel_definitions._deserialize_cbor(
                data["ChannelDefinitions"]
            )
        )
    if data.get("Tags") is not None:
        import capo_transcribe.types.tag_list

        out["tags"] = capo_transcribe.types.tag_list._deserialize_cbor(data["Tags"])
    return out
