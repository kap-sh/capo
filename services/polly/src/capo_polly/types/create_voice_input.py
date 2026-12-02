"""Generated from Smithy shape ``com.amazonaws.polly#CreateVoiceInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_polly.errors import DeserializationError

if TYPE_CHECKING:
    import capo_polly.types.client_token
    import capo_polly.types.custom_voice_language_code
    import capo_polly.types.custom_voice_name
    import capo_polly.types.customer_managed_encryption
    import capo_polly.types.tag_map
    import capo_polly.types.terms_accepted
    import capo_polly.types.voice_creation_data


class CreateVoiceInput(TypedDict, closed=True):
    name: "capo_polly.types.custom_voice_name.CustomVoiceName"
    """<p>The name of the voice. Use the name to identify the voice in your application. The name can contain letters, digits, hyphens, and underscores, and can be up to 64 characters long. The name doesn't have to be unique. The name isn't the voice ID, which Amazon Polly assigns.</p>"""
    language_code: "capo_polly.types.custom_voice_language_code.CustomVoiceLanguageCode"
    """<p>The language of the recordings, for example, <code>en-US</code>. Amazon Polly doesn't detect the language from the recordings.</p>"""
    terms_accepted: "capo_polly.types.terms_accepted.TermsAccepted"
    """<p>Confirms the following two statements:</p> <ul> <li> <p>"I confirm that I have obtained all necessary consents required under any applicable laws and regulations, including biometric privacy laws, from the owner of this voice to clone these voice samples."</p> </li> <li> <p>"I confirm that I will not use the generated content for any illegal, fraudulent, or harmful purpose and reaffirm my obligation to abide by the AWS Service Terms, Biometric Notice and Consent Terms, AWS Responsible AI Policy, and AWS Acceptable Use Policy."</p> </li> </ul> <p>You can read the <a href="https://aws.amazon.com/service-terms/">AWS Service Terms</a>, the <a href="https://aws.amazon.com/legal/biometric-notice-and-consent-terms/">Biometric Notice and Consent Terms</a>, the <a href="https://aws.amazon.com/ai/responsible-ai/policy/">AWS Responsible AI Policy</a>, and the <a href="https://aws.amazon.com/aup/">AWS Acceptable Use Policy</a> on the Amazon Web Services website.</p> <p>You must set this parameter to <code>true</code> to create a voice. Otherwise, the request fails with <code>ValidationException</code>.</p>"""
    voice_creation_data: "capo_polly.types.voice_creation_data.VoiceCreationData"
    """<p>The recordings that Amazon Polly uses to create the voice.</p>"""
    customer_managed_encryption: NotRequired[
        "capo_polly.types.customer_managed_encryption.CustomerManagedEncryption"
    ]
    """<p>The customer managed key that you want Amazon Polly to encrypt the voice with. If you omit this parameter, Amazon Polly encrypts the voice with an Amazon Web Services owned key.</p>"""
    tags: NotRequired["capo_polly.types.tag_map.TagMap"]
    """<p>The tags that you apply to the voice to help you categorize and organize it. Each tag consists of a key and an optional value, both of which you define.</p>"""
    client_token: NotRequired["capo_polly.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you don't specify a client token, the Amazon Web Services SDKs generate one for you. If you retry a request that succeeded with the same client token and the same parameters, Amazon Polly returns the voice that the first request created and doesn't create a second voice.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateVoiceInput) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    import capo_polly.types.custom_voice_language_code

    out["LanguageCode"] = capo_polly.types.custom_voice_language_code.serialize_json(
        value["language_code"]
    )
    out["TermsAccepted"] = value["terms_accepted"]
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
    if "tags" in value:
        import capo_polly.types.tag_map

        out["Tags"] = capo_polly.types.tag_map.serialize_json(value["tags"])
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    return out


def deserialize_json(data: dict) -> CreateVoiceInput:
    out: CreateVoiceInput = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("LanguageCode") is not None:
        import capo_polly.types.custom_voice_language_code

        out["language_code"] = (
            capo_polly.types.custom_voice_language_code.deserialize_json(
                data["LanguageCode"]
            )
        )
    else:
        import typing

        out["language_code"] = typing.cast(
            "capo_polly.types.custom_voice_language_code.CustomVoiceLanguageCode", ""
        )
    if data.get("TermsAccepted") is not None:
        out["terms_accepted"] = data["TermsAccepted"]
    else:
        out["terms_accepted"] = False
    if data.get("VoiceCreationData") is not None:
        import capo_polly.types.voice_creation_data

        out["voice_creation_data"] = (
            capo_polly.types.voice_creation_data.deserialize_json(
                data["VoiceCreationData"]
            )
        )
    else:
        raise DeserializationError("CreateVoiceInput.voice_creation_data required")
    if data.get("CustomerManagedEncryption") is not None:
        import capo_polly.types.customer_managed_encryption

        out["customer_managed_encryption"] = (
            capo_polly.types.customer_managed_encryption.deserialize_json(
                data["CustomerManagedEncryption"]
            )
        )
    if data.get("Tags") is not None:
        import capo_polly.types.tag_map

        out["tags"] = capo_polly.types.tag_map.deserialize_json(data["Tags"])
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    return out


def redact_sensitive(value: CreateVoiceInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "voice_creation_data" in value:
        import capo_polly.types.voice_creation_data

        out["voice_creation_data"] = (
            capo_polly.types.voice_creation_data.redact_sensitive(
                value["voice_creation_data"]
            )
        )
    return out
