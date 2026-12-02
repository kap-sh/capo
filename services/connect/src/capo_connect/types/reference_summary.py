"""Generated from Smithy shape ``com.amazonaws.connect#ReferenceSummary``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_connect.errors import DeserializationError, SerializationError
from capo_connect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_connect.types.attachment_reference
    import capo_connect.types.contact_analysis_reference
    import capo_connect.types.date_reference
    import capo_connect.types.email_message_reference
    import capo_connect.types.email_reference
    import capo_connect.types.number_reference
    import capo_connect.types.string_reference
    import capo_connect.types.url_reference
    import capo_connect.types.voicemail_analysis_reference
    import capo_connect.types.voicemail_recording_reference


class ReferenceSummaryUrlMember(TypedDict, closed=True):
    Url: "capo_connect.types.url_reference.UrlReference"


class ReferenceSummaryAttachmentMember(TypedDict, closed=True):
    Attachment: "capo_connect.types.attachment_reference.AttachmentReference"


class ReferenceSummaryEmailMessageMember(TypedDict, closed=True):
    EmailMessage: "capo_connect.types.email_message_reference.EmailMessageReference"


class ReferenceSummaryEmailMessageRedactedMember(TypedDict, closed=True):
    EmailMessageRedacted: (
        "capo_connect.types.email_message_reference.EmailMessageReference"
    )


class ReferenceSummaryEmailMessagePlainTextMember(TypedDict, closed=True):
    EmailMessagePlainText: (
        "capo_connect.types.email_message_reference.EmailMessageReference"
    )


class ReferenceSummaryEmailMessagePlainTextRedactedMember(TypedDict, closed=True):
    EmailMessagePlainTextRedacted: (
        "capo_connect.types.email_message_reference.EmailMessageReference"
    )


class ReferenceSummaryStringMember(TypedDict, closed=True):
    String: "capo_connect.types.string_reference.StringReference"


class ReferenceSummaryNumberMember(TypedDict, closed=True):
    Number: "capo_connect.types.number_reference.NumberReference"


class ReferenceSummaryDateMember(TypedDict, closed=True):
    Date: "capo_connect.types.date_reference.DateReference"


class ReferenceSummaryEmailMember(TypedDict, closed=True):
    Email: "capo_connect.types.email_reference.EmailReference"


class ReferenceSummaryContactAnalysisMember(TypedDict, closed=True):
    ContactAnalysis: (
        "capo_connect.types.contact_analysis_reference.ContactAnalysisReference"
    )


class ReferenceSummaryVoicemailRecordingMember(TypedDict, closed=True):
    VoicemailRecording: (
        "capo_connect.types.voicemail_recording_reference.VoicemailRecordingReference"
    )


class ReferenceSummaryVoicemailRecordingRedactedMember(TypedDict, closed=True):
    VoicemailRecordingRedacted: (
        "capo_connect.types.voicemail_recording_reference.VoicemailRecordingReference"
    )


class ReferenceSummaryVoicemailAnalysisMember(TypedDict, closed=True):
    VoicemailAnalysis: (
        "capo_connect.types.voicemail_analysis_reference.VoicemailAnalysisReference"
    )


class ReferenceSummaryVoicemailAnalysisRedactedMember(TypedDict, closed=True):
    VoicemailAnalysisRedacted: (
        "capo_connect.types.voicemail_analysis_reference.VoicemailAnalysisReference"
    )


ReferenceSummary: TypeAlias = (
    ReferenceSummaryUrlMember
    | ReferenceSummaryAttachmentMember
    | ReferenceSummaryEmailMessageMember
    | ReferenceSummaryEmailMessageRedactedMember
    | ReferenceSummaryEmailMessagePlainTextMember
    | ReferenceSummaryEmailMessagePlainTextRedactedMember
    | ReferenceSummaryStringMember
    | ReferenceSummaryNumberMember
    | ReferenceSummaryDateMember
    | ReferenceSummaryEmailMember
    | ReferenceSummaryContactAnalysisMember
    | ReferenceSummaryVoicemailRecordingMember
    | ReferenceSummaryVoicemailRecordingRedactedMember
    | ReferenceSummaryVoicemailAnalysisMember
    | ReferenceSummaryVoicemailAnalysisRedactedMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: ReferenceSummary) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ReferenceSummary: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Url" in value:
        import capo_connect.types.url_reference

        return {"Url": capo_connect.types.url_reference.serialize_json(value["Url"])}
    elif "Attachment" in value:
        import capo_connect.types.attachment_reference

        return {
            "Attachment": capo_connect.types.attachment_reference.serialize_json(
                value["Attachment"]
            )
        }
    elif "EmailMessage" in value:
        import capo_connect.types.email_message_reference

        return {
            "EmailMessage": capo_connect.types.email_message_reference.serialize_json(
                value["EmailMessage"]
            )
        }
    elif "EmailMessageRedacted" in value:
        import capo_connect.types.email_message_reference

        return {
            "EmailMessageRedacted": capo_connect.types.email_message_reference.serialize_json(
                value["EmailMessageRedacted"]
            )
        }
    elif "EmailMessagePlainText" in value:
        import capo_connect.types.email_message_reference

        return {
            "EmailMessagePlainText": capo_connect.types.email_message_reference.serialize_json(
                value["EmailMessagePlainText"]
            )
        }
    elif "EmailMessagePlainTextRedacted" in value:
        import capo_connect.types.email_message_reference

        return {
            "EmailMessagePlainTextRedacted": capo_connect.types.email_message_reference.serialize_json(
                value["EmailMessagePlainTextRedacted"]
            )
        }
    elif "String" in value:
        import capo_connect.types.string_reference

        return {
            "String": capo_connect.types.string_reference.serialize_json(
                value["String"]
            )
        }
    elif "Number" in value:
        import capo_connect.types.number_reference

        return {
            "Number": capo_connect.types.number_reference.serialize_json(
                value["Number"]
            )
        }
    elif "Date" in value:
        import capo_connect.types.date_reference

        return {"Date": capo_connect.types.date_reference.serialize_json(value["Date"])}
    elif "Email" in value:
        import capo_connect.types.email_reference

        return {
            "Email": capo_connect.types.email_reference.serialize_json(value["Email"])
        }
    elif "ContactAnalysis" in value:
        import capo_connect.types.contact_analysis_reference

        return {
            "ContactAnalysis": capo_connect.types.contact_analysis_reference.serialize_json(
                value["ContactAnalysis"]
            )
        }
    elif "VoicemailRecording" in value:
        import capo_connect.types.voicemail_recording_reference

        return {
            "VoicemailRecording": capo_connect.types.voicemail_recording_reference.serialize_json(
                value["VoicemailRecording"]
            )
        }
    elif "VoicemailRecordingRedacted" in value:
        import capo_connect.types.voicemail_recording_reference

        return {
            "VoicemailRecordingRedacted": capo_connect.types.voicemail_recording_reference.serialize_json(
                value["VoicemailRecordingRedacted"]
            )
        }
    elif "VoicemailAnalysis" in value:
        import capo_connect.types.voicemail_analysis_reference

        return {
            "VoicemailAnalysis": capo_connect.types.voicemail_analysis_reference.serialize_json(
                value["VoicemailAnalysis"]
            )
        }
    elif "VoicemailAnalysisRedacted" in value:
        import capo_connect.types.voicemail_analysis_reference

        return {
            "VoicemailAnalysisRedacted": capo_connect.types.voicemail_analysis_reference.serialize_json(
                value["VoicemailAnalysisRedacted"]
            )
        }
    else:
        raise SerializationError("ReferenceSummary: no variant present")


def deserialize_json(data: dict) -> ReferenceSummary:
    if data.get("Url") is not None:
        import capo_connect.types.url_reference

        return {"Url": capo_connect.types.url_reference.deserialize_json(data["Url"])}
    elif data.get("Attachment") is not None:
        import capo_connect.types.attachment_reference

        return {
            "Attachment": capo_connect.types.attachment_reference.deserialize_json(
                data["Attachment"]
            )
        }
    elif data.get("EmailMessage") is not None:
        import capo_connect.types.email_message_reference

        return {
            "EmailMessage": capo_connect.types.email_message_reference.deserialize_json(
                data["EmailMessage"]
            )
        }
    elif data.get("EmailMessageRedacted") is not None:
        import capo_connect.types.email_message_reference

        return {
            "EmailMessageRedacted": capo_connect.types.email_message_reference.deserialize_json(
                data["EmailMessageRedacted"]
            )
        }
    elif data.get("EmailMessagePlainText") is not None:
        import capo_connect.types.email_message_reference

        return {
            "EmailMessagePlainText": capo_connect.types.email_message_reference.deserialize_json(
                data["EmailMessagePlainText"]
            )
        }
    elif data.get("EmailMessagePlainTextRedacted") is not None:
        import capo_connect.types.email_message_reference

        return {
            "EmailMessagePlainTextRedacted": capo_connect.types.email_message_reference.deserialize_json(
                data["EmailMessagePlainTextRedacted"]
            )
        }
    elif data.get("String") is not None:
        import capo_connect.types.string_reference

        return {
            "String": capo_connect.types.string_reference.deserialize_json(
                data["String"]
            )
        }
    elif data.get("Number") is not None:
        import capo_connect.types.number_reference

        return {
            "Number": capo_connect.types.number_reference.deserialize_json(
                data["Number"]
            )
        }
    elif data.get("Date") is not None:
        import capo_connect.types.date_reference

        return {
            "Date": capo_connect.types.date_reference.deserialize_json(data["Date"])
        }
    elif data.get("Email") is not None:
        import capo_connect.types.email_reference

        return {
            "Email": capo_connect.types.email_reference.deserialize_json(data["Email"])
        }
    elif data.get("ContactAnalysis") is not None:
        import capo_connect.types.contact_analysis_reference

        return {
            "ContactAnalysis": capo_connect.types.contact_analysis_reference.deserialize_json(
                data["ContactAnalysis"]
            )
        }
    elif data.get("VoicemailRecording") is not None:
        import capo_connect.types.voicemail_recording_reference

        return {
            "VoicemailRecording": capo_connect.types.voicemail_recording_reference.deserialize_json(
                data["VoicemailRecording"]
            )
        }
    elif data.get("VoicemailRecordingRedacted") is not None:
        import capo_connect.types.voicemail_recording_reference

        return {
            "VoicemailRecordingRedacted": capo_connect.types.voicemail_recording_reference.deserialize_json(
                data["VoicemailRecordingRedacted"]
            )
        }
    elif data.get("VoicemailAnalysis") is not None:
        import capo_connect.types.voicemail_analysis_reference

        return {
            "VoicemailAnalysis": capo_connect.types.voicemail_analysis_reference.deserialize_json(
                data["VoicemailAnalysis"]
            )
        }
    elif data.get("VoicemailAnalysisRedacted") is not None:
        import capo_connect.types.voicemail_analysis_reference

        return {
            "VoicemailAnalysisRedacted": capo_connect.types.voicemail_analysis_reference.deserialize_json(
                data["VoicemailAnalysisRedacted"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ReferenceSummary: no recognized variant key")
