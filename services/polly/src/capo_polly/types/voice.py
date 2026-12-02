"""Generated from Smithy shape ``com.amazonaws.polly#Voice``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_polly.types.customer_managed_encryption
    import capo_polly.types.date_time
    import capo_polly.types.engine_list
    import capo_polly.types.gender
    import capo_polly.types.language_code
    import capo_polly.types.language_code_list
    import capo_polly.types.language_name
    import capo_polly.types.status_reason
    import capo_polly.types.voice_arn
    import capo_polly.types.voice_creation_data
    import capo_polly.types.voice_id
    import capo_polly.types.voice_name
    import capo_polly.types.voice_origin
    import capo_polly.types.voice_status


class Voice(TypedDict, closed=True):
    arn: NotRequired["capo_polly.types.voice_arn.VoiceArn"]
    """<p>The Amazon Resource Name (ARN) of a custom voice, in the form <code>arn:partition:polly:region:account-id:voice/voice-id</code>. <code>CreateVoice</code> and <code>GetVoice</code> return this field. Voices that Amazon Polly provides don't have an ARN.</p>"""
    gender: NotRequired["capo_polly.types.gender.Gender"]
    """<p>The gender of the voice. Custom voices don't include this field.</p>"""
    id: NotRequired["capo_polly.types.voice_id.VoiceId"]
    """<p>The voice ID that Amazon Polly assigns. You specify this ID when you call the <code>SynthesizeSpeech</code> operation. For a custom voice, Amazon Polly assigns an ID that consists of <code>vc-</code> followed by hexadecimal characters, for example, <code>vc-9a8fa85dd3</code>.</p>"""
    language_code: NotRequired["capo_polly.types.language_code.LanguageCode"]
    """<p>Language code of the voice.</p>"""
    language_name: NotRequired["capo_polly.types.language_name.LanguageName"]
    """<p>Human readable name of the language in English.</p>"""
    name: NotRequired["capo_polly.types.voice_name.VoiceName"]
    """<p>The name of the voice, for example, Salli or Kendra. The name is human-readable, and you might display it in your application. For a custom voice, this is the <code>Name</code> that you specified in <code>CreateVoice</code>.</p>"""
    origin: NotRequired["capo_polly.types.voice_origin.VoiceOrigin"]
    """<p>Indicates who provides the voice. The origin is one of the following:</p> <dl> <dt>aws</dt> <dd> <p>A voice that Amazon Polly provides.</p> </dd> <dt>customer</dt> <dd> <p>A custom voice that you created with <code>CreateVoice</code>.</p> </dd> </dl>"""
    status: NotRequired["capo_polly.types.voice_status.VoiceStatus"]
    """<p>The status of a custom voice. Voices that Amazon Polly provides don't include this field. The status is one of the following:</p> <dl> <dt>pending</dt> <dd> <p>Amazon Polly is creating the voice.</p> </dd> <dt>active</dt> <dd> <p>The voice is ready for speech synthesis.</p> </dd> <dt>failed</dt> <dd> <p>Amazon Polly couldn't create the voice. <code>StatusReason</code> describes why.</p> </dd> </dl>"""
    status_reason: NotRequired["capo_polly.types.status_reason.StatusReason"]
    """<p>Additional information about the status of a custom voice. When the status is <code>failed</code>, this field describes why Amazon Polly couldn't create the voice.</p>"""
    additional_language_codes: NotRequired[
        "capo_polly.types.language_code_list.LanguageCodeList"
    ]
    """<p>Additional codes for languages available for the specified voice in addition to its default language. </p> <p>For example, the default language for Aditi is Indian English (en-IN) because it was first used for that language. Since Aditi is bilingual and fluent in both Indian English and Hindi, this parameter would show the code <code>hi-IN</code>.</p>"""
    supported_engines: NotRequired["capo_polly.types.engine_list.EngineList"]
    """<p>Specifies which engines (<code>standard</code>, <code>neural</code>, <code>long-form</code> or <code>generative</code>) are supported by a given voice.</p>"""
    voice_creation_data: NotRequired[
        "capo_polly.types.voice_creation_data.VoiceCreationData"
    ]
    """<p>The data from which you created the custom voice. <code>CreateVoice</code> and <code>GetVoice</code> return this field. The response doesn't include the audio: a recording that Amazon Polly read from Amazon S3 includes its <code>S3Url</code>, and a recording that you passed as <code>Bytes</code> has no fields in <code>Data</code>.</p>"""
    customer_managed_encryption: NotRequired[
        "capo_polly.types.customer_managed_encryption.CustomerManagedEncryption"
    ]
    """<p>The customer managed key that encrypts your custom voice. <code>CreateVoice</code> and <code>GetVoice</code> return this field if you specified a key in <code>CreateVoice</code>.</p>"""
    creation_time: NotRequired["capo_polly.types.date_time.DateTime"]
    """<p>The date and time when you created the custom voice. Voices that Amazon Polly provides don't include this field.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: Voice) -> dict:
    out: dict = {}
    if "arn" in value:
        out["Arn"] = value["arn"]
    if "gender" in value:
        import capo_polly.types.gender

        out["Gender"] = capo_polly.types.gender.serialize_json(value["gender"])
    if "id" in value:
        import capo_polly.types.voice_id

        out["Id"] = capo_polly.types.voice_id.serialize_json(value["id"])
    if "language_code" in value:
        import capo_polly.types.language_code

        out["LanguageCode"] = capo_polly.types.language_code.serialize_json(
            value["language_code"]
        )
    if "language_name" in value:
        out["LanguageName"] = value["language_name"]
    if "name" in value:
        out["Name"] = value["name"]
    if "origin" in value:
        import capo_polly.types.voice_origin

        out["Origin"] = capo_polly.types.voice_origin.serialize_json(value["origin"])
    if "status" in value:
        import capo_polly.types.voice_status

        out["Status"] = capo_polly.types.voice_status.serialize_json(value["status"])
    if "status_reason" in value:
        out["StatusReason"] = value["status_reason"]
    if "additional_language_codes" in value:
        import capo_polly.types.language_code_list

        out["AdditionalLanguageCodes"] = (
            capo_polly.types.language_code_list.serialize_json(
                value["additional_language_codes"]
            )
        )
    if "supported_engines" in value:
        import capo_polly.types.engine_list

        out["SupportedEngines"] = capo_polly.types.engine_list.serialize_json(
            value["supported_engines"]
        )
    if "voice_creation_data" in value:
        import capo_polly.types.voice_creation_data

        out["VoiceCreationData"] = capo_polly.types.voice_creation_data.serialize_json(
            value["voice_creation_data"]
        )
    if "customer_managed_encryption" in value:
        import capo_polly.types.customer_managed_encryption

        out["CustomerManagedEncryption"] = (
            capo_polly.types.customer_managed_encryption.serialize_json(
                value["customer_managed_encryption"]
            )
        )
    if "creation_time" in value:
        import capo_polly.types.date_time

        out["CreationTime"] = capo_polly.types.date_time.serialize_json(
            value["creation_time"]
        )
    return out


def deserialize_json(data: dict) -> Voice:
    out: Voice = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Gender") is not None:
        import capo_polly.types.gender

        out["gender"] = capo_polly.types.gender.deserialize_json(data["Gender"])
    if data.get("Id") is not None:
        import capo_polly.types.voice_id

        out["id"] = capo_polly.types.voice_id.deserialize_json(data["Id"])
    if data.get("LanguageCode") is not None:
        import capo_polly.types.language_code

        out["language_code"] = capo_polly.types.language_code.deserialize_json(
            data["LanguageCode"]
        )
    if data.get("LanguageName") is not None:
        out["language_name"] = data["LanguageName"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Origin") is not None:
        import capo_polly.types.voice_origin

        out["origin"] = capo_polly.types.voice_origin.deserialize_json(data["Origin"])
    if data.get("Status") is not None:
        import capo_polly.types.voice_status

        out["status"] = capo_polly.types.voice_status.deserialize_json(data["Status"])
    if data.get("StatusReason") is not None:
        out["status_reason"] = data["StatusReason"]
    if data.get("AdditionalLanguageCodes") is not None:
        import capo_polly.types.language_code_list

        out["additional_language_codes"] = (
            capo_polly.types.language_code_list.deserialize_json(
                data["AdditionalLanguageCodes"]
            )
        )
    if data.get("SupportedEngines") is not None:
        import capo_polly.types.engine_list

        out["supported_engines"] = capo_polly.types.engine_list.deserialize_json(
            data["SupportedEngines"]
        )
    if data.get("VoiceCreationData") is not None:
        import capo_polly.types.voice_creation_data

        out["voice_creation_data"] = (
            capo_polly.types.voice_creation_data.deserialize_json(
                data["VoiceCreationData"]
            )
        )
    if data.get("CustomerManagedEncryption") is not None:
        import capo_polly.types.customer_managed_encryption

        out["customer_managed_encryption"] = (
            capo_polly.types.customer_managed_encryption.deserialize_json(
                data["CustomerManagedEncryption"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_polly.types.date_time

        out["creation_time"] = capo_polly.types.date_time.deserialize_json(
            data["CreationTime"]
        )
    return out


def redact_sensitive(value: Voice) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "voice_creation_data" in value:
        import capo_polly.types.voice_creation_data

        out["voice_creation_data"] = (
            capo_polly.types.voice_creation_data.redact_sensitive(
                value["voice_creation_data"]
            )
        )
    return out
