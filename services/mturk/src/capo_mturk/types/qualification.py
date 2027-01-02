"""Generated from Smithy shape ``com.amazonaws.mturk#Qualification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mturk.types.customer_id
    import capo_mturk.types.entity_id
    import capo_mturk.types.integer
    import capo_mturk.types.locale
    import capo_mturk.types.qualification_status
    import capo_mturk.types.timestamp


class Qualification(TypedDict, closed=True):
    qualification_type_id: NotRequired["capo_mturk.types.entity_id.EntityId"]
    """<p> The ID of the Qualification type for the Qualification.</p>"""
    worker_id: NotRequired["capo_mturk.types.customer_id.CustomerId"]
    """<p> The ID of the Worker who possesses the Qualification. </p>"""
    grant_time: NotRequired["capo_mturk.types.timestamp.Timestamp"]
    """<p> The date and time the Qualification was granted to the Worker. If the Worker's Qualification was revoked, and then re-granted based on a new Qualification request, GrantTime is the date and time of the last call to the AcceptQualificationRequest operation.</p>"""
    integer_value: NotRequired["capo_mturk.types.integer.Integer"]
    """<p> The value (score) of the Qualification, if the Qualification has an integer value.</p>"""
    locale_value: NotRequired["capo_mturk.types.locale.Locale"]
    status: NotRequired["capo_mturk.types.qualification_status.QualificationStatus"]
    """<p> The status of the Qualification. Valid values are Granted | Revoked.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Qualification:
    out: Qualification = {}  # type: ignore[typeddict-item]
    if data.get("QualificationTypeId") is not None:
        out["qualification_type_id"] = data["QualificationTypeId"]
    if data.get("WorkerId") is not None:
        out["worker_id"] = data["WorkerId"]
    if data.get("GrantTime") is not None:
        import capo_mturk.types.timestamp

        out["grant_time"] = capo_mturk.types.timestamp._deserialize_aws_json_1_1(
            data["GrantTime"]
        )
    if data.get("IntegerValue") is not None:
        out["integer_value"] = data["IntegerValue"]
    if data.get("LocaleValue") is not None:
        import capo_mturk.types.locale

        out["locale_value"] = capo_mturk.types.locale._deserialize_aws_json_1_1(
            data["LocaleValue"]
        )
    if data.get("Status") is not None:
        import capo_mturk.types.qualification_status

        out["status"] = capo_mturk.types.qualification_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    return out
