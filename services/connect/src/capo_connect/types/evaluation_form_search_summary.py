"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationFormSearchSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.boolean
    import capo_connect.types.contact_interaction_type
    import capo_connect.types.evaluation_form_ai_version
    import capo_connect.types.evaluation_form_automated_participant_role
    import capo_connect.types.evaluation_form_description
    import capo_connect.types.evaluation_form_language_code
    import capo_connect.types.evaluation_form_title
    import capo_connect.types.evaluation_form_version_status
    import capo_connect.types.resource_id
    import capo_connect.types.tag_map
    import capo_connect.types.timestamp
    import capo_connect.types.version_number


class EvaluationFormSearchSummary(TypedDict, closed=True):
    evaluation_form_id: "capo_connect.types.resource_id.ResourceId"
    """<p>The unique identifier for the evaluation form.</p>"""
    evaluation_form_arn: "capo_connect.types.arn.ARN"
    """<p>The Amazon Resource Name (ARN) for the evaluation form resource.</p>"""
    title: "capo_connect.types.evaluation_form_title.EvaluationFormTitle"
    """<p>The title of the evaluation form.</p>"""
    status: (
        "capo_connect.types.evaluation_form_version_status.EvaluationFormVersionStatus"
    )
    """<p>The status of the evaluation form.</p>"""
    description: NotRequired[
        "capo_connect.types.evaluation_form_description.EvaluationFormDescription"
    ]
    """<p>The description of the evaluation form.</p>"""
    created_time: "capo_connect.types.timestamp.Timestamp"
    """<p>When the evaluation form was created.</p>"""
    created_by: "capo_connect.types.arn.ARN"
    """<p>Who created the evaluation form.</p>"""
    last_modified_time: "capo_connect.types.timestamp.Timestamp"
    """<p>When the evaluation form was last changed.</p>"""
    last_modified_by: "capo_connect.types.arn.ARN"
    """<p>Who changed the evaluation form.</p>"""
    last_activated_time: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>When the evaluation format was last activated.</p>"""
    last_activated_by: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The ID of user who last activated evaluation form.</p>"""
    latest_version: "capo_connect.types.version_number.VersionNumber"
    """<p>Latest version of the evaluation form.</p>"""
    active_version: NotRequired["capo_connect.types.version_number.VersionNumber"]
    """<p>Active version of the evaluation form.</p>"""
    auto_evaluation_enabled: "capo_connect.types.boolean.Boolean"
    """<p>Whether automated evaluation is enabled.</p>"""
    evaluation_form_language: NotRequired[
        "capo_connect.types.evaluation_form_language_code.EvaluationFormLanguageCode"
    ]
    """<p>The language of the evaluation form.</p>"""
    contact_interaction_type: NotRequired[
        "capo_connect.types.contact_interaction_type.ContactInteractionType"
    ]
    """<p>The contact interaction type for this evaluation form.</p>"""
    automated_participant_role: NotRequired[
        "capo_connect.types.evaluation_form_automated_participant_role.EvaluationFormAutomatedParticipantRole"
    ]
    """<p>The role of the automated participant that this evaluation form targets. This applies when the <code>ContactInteractionType</code> is <code>AUTOMATED</code>, and identifies which automated participant the evaluation is for, such as an Amazon Lex bot (<code>LEX_BOT</code>), an AI agent (<code>AI_AGENT</code>), or the system (<code>SYSTEM</code>).</p>"""
    tags: NotRequired["capo_connect.types.tag_map.TagMap"]
    """<p>The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1", "key2":"value2"} }.</p>"""
    ai_version: NotRequired[
        "capo_connect.types.evaluation_form_ai_version.EvaluationFormAIVersion"
    ]
    """<p>The AI version to use for the evaluation form. This specifies which AI model version is used for automated evaluations.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: EvaluationFormSearchSummary) -> dict:
    out: dict = {}
    out["EvaluationFormId"] = value["evaluation_form_id"]
    out["EvaluationFormArn"] = value["evaluation_form_arn"]
    out["Title"] = value["title"]
    import capo_connect.types.evaluation_form_version_status

    out["Status"] = capo_connect.types.evaluation_form_version_status.serialize_json(
        value["status"]
    )
    if "description" in value:
        out["Description"] = value["description"]
    import capo_connect.types.timestamp

    out["CreatedTime"] = capo_connect.types.timestamp.serialize_json(
        value["created_time"]
    )
    out["CreatedBy"] = value["created_by"]
    import capo_connect.types.timestamp

    out["LastModifiedTime"] = capo_connect.types.timestamp.serialize_json(
        value["last_modified_time"]
    )
    out["LastModifiedBy"] = value["last_modified_by"]
    if "last_activated_time" in value:
        import capo_connect.types.timestamp

        out["LastActivatedTime"] = capo_connect.types.timestamp.serialize_json(
            value["last_activated_time"]
        )
    if "last_activated_by" in value:
        out["LastActivatedBy"] = value["last_activated_by"]
    out["LatestVersion"] = value["latest_version"]
    if "active_version" in value:
        out["ActiveVersion"] = value["active_version"]
    out["AutoEvaluationEnabled"] = value.get("auto_evaluation_enabled", False)
    if "evaluation_form_language" in value:
        import capo_connect.types.evaluation_form_language_code

        out["EvaluationFormLanguage"] = (
            capo_connect.types.evaluation_form_language_code.serialize_json(
                value["evaluation_form_language"]
            )
        )
    if "contact_interaction_type" in value:
        import capo_connect.types.contact_interaction_type

        out["ContactInteractionType"] = (
            capo_connect.types.contact_interaction_type.serialize_json(
                value["contact_interaction_type"]
            )
        )
    if "automated_participant_role" in value:
        import capo_connect.types.evaluation_form_automated_participant_role

        out["AutomatedParticipantRole"] = (
            capo_connect.types.evaluation_form_automated_participant_role.serialize_json(
                value["automated_participant_role"]
            )
        )
    if "tags" in value:
        import capo_connect.types.tag_map

        out["Tags"] = capo_connect.types.tag_map.serialize_json(value["tags"])
    if "ai_version" in value:
        out["AIVersion"] = value["ai_version"]
    return out


def deserialize_json(data: dict) -> EvaluationFormSearchSummary:
    out: EvaluationFormSearchSummary = {}  # type: ignore[typeddict-item]
    if data.get("EvaluationFormId") is not None:
        out["evaluation_form_id"] = data["EvaluationFormId"]
    else:
        out["evaluation_form_id"] = ""
    if data.get("EvaluationFormArn") is not None:
        out["evaluation_form_arn"] = data["EvaluationFormArn"]
    else:
        out["evaluation_form_arn"] = ""
    if data.get("Title") is not None:
        out["title"] = data["Title"]
    else:
        out["title"] = ""
    if data.get("Status") is not None:
        import capo_connect.types.evaluation_form_version_status

        out["status"] = (
            capo_connect.types.evaluation_form_version_status.deserialize_json(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_connect.types.evaluation_form_version_status.EvaluationFormVersionStatus",
            "",
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("CreatedTime") is not None:
        import capo_connect.types.timestamp

        out["created_time"] = capo_connect.types.timestamp.deserialize_json(
            data["CreatedTime"]
        )
    else:
        import datetime

        out["created_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("CreatedBy") is not None:
        out["created_by"] = data["CreatedBy"]
    else:
        out["created_by"] = ""
    if data.get("LastModifiedTime") is not None:
        import capo_connect.types.timestamp

        out["last_modified_time"] = capo_connect.types.timestamp.deserialize_json(
            data["LastModifiedTime"]
        )
    else:
        import datetime

        out["last_modified_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("LastModifiedBy") is not None:
        out["last_modified_by"] = data["LastModifiedBy"]
    else:
        out["last_modified_by"] = ""
    if data.get("LastActivatedTime") is not None:
        import capo_connect.types.timestamp

        out["last_activated_time"] = capo_connect.types.timestamp.deserialize_json(
            data["LastActivatedTime"]
        )
    if data.get("LastActivatedBy") is not None:
        out["last_activated_by"] = data["LastActivatedBy"]
    if data.get("LatestVersion") is not None:
        out["latest_version"] = data["LatestVersion"]
    else:
        out["latest_version"] = 0
    if data.get("ActiveVersion") is not None:
        out["active_version"] = data["ActiveVersion"]
    if data.get("AutoEvaluationEnabled") is not None:
        out["auto_evaluation_enabled"] = data["AutoEvaluationEnabled"]
    else:
        out["auto_evaluation_enabled"] = False
    if data.get("EvaluationFormLanguage") is not None:
        import capo_connect.types.evaluation_form_language_code

        out["evaluation_form_language"] = (
            capo_connect.types.evaluation_form_language_code.deserialize_json(
                data["EvaluationFormLanguage"]
            )
        )
    if data.get("ContactInteractionType") is not None:
        import capo_connect.types.contact_interaction_type

        out["contact_interaction_type"] = (
            capo_connect.types.contact_interaction_type.deserialize_json(
                data["ContactInteractionType"]
            )
        )
    if data.get("AutomatedParticipantRole") is not None:
        import capo_connect.types.evaluation_form_automated_participant_role

        out["automated_participant_role"] = (
            capo_connect.types.evaluation_form_automated_participant_role.deserialize_json(
                data["AutomatedParticipantRole"]
            )
        )
    if data.get("Tags") is not None:
        import capo_connect.types.tag_map

        out["tags"] = capo_connect.types.tag_map.deserialize_json(data["Tags"])
    if data.get("AIVersion") is not None:
        out["ai_version"] = data["AIVersion"]
    return out
