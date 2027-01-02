"""Generated from Smithy shape ``com.amazonaws.kendra#ExperiencesSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.experience_endpoints
    import capo_kendra.types.experience_id
    import capo_kendra.types.experience_name
    import capo_kendra.types.experience_status
    import capo_kendra.types.timestamp


class ExperiencesSummary(TypedDict, closed=True):
    name: NotRequired["capo_kendra.types.experience_name.ExperienceName"]
    """<p>The name of your Amazon Kendra experience.</p>"""
    id: NotRequired["capo_kendra.types.experience_id.ExperienceId"]
    """<p>The identifier of your Amazon Kendra experience.</p>"""
    created_at: NotRequired["capo_kendra.types.timestamp.Timestamp"]
    """<p>The Unix timestamp when your Amazon Kendra experience was created.</p>"""
    status: NotRequired["capo_kendra.types.experience_status.ExperienceStatus"]
    """<p>The processing status of your Amazon Kendra experience.</p>"""
    endpoints: NotRequired["capo_kendra.types.experience_endpoints.ExperienceEndpoints"]
    """<p>The endpoint URLs for your Amazon Kendra experiences. The URLs are unique and fully hosted by Amazon Web Services.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ExperiencesSummary:
    out: ExperiencesSummary = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("CreatedAt") is not None:
        import capo_kendra.types.timestamp

        out["created_at"] = capo_kendra.types.timestamp._deserialize_aws_json_1_1(
            data["CreatedAt"]
        )
    if data.get("Status") is not None:
        import capo_kendra.types.experience_status

        out["status"] = capo_kendra.types.experience_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("Endpoints") is not None:
        import capo_kendra.types.experience_endpoints

        out["endpoints"] = (
            capo_kendra.types.experience_endpoints._deserialize_aws_json_1_1(
                data["Endpoints"]
            )
        )
    return out
