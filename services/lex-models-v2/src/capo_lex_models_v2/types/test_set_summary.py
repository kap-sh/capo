"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#TestSetSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.count
    import capo_lex_models_v2.types.description
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.name
    import capo_lex_models_v2.types.role_arn
    import capo_lex_models_v2.types.test_set_modality
    import capo_lex_models_v2.types.test_set_status
    import capo_lex_models_v2.types.test_set_storage_location
    import capo_lex_models_v2.types.timestamp


class TestSetSummary(TypedDict, closed=True):
    test_set_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The unique identifier of the test set.</p>"""
    test_set_name: NotRequired["capo_lex_models_v2.types.name.Name"]
    """<p>The name of the test set.</p>"""
    description: NotRequired["capo_lex_models_v2.types.description.Description"]
    """<p>The description of the test set.</p>"""
    modality: NotRequired["capo_lex_models_v2.types.test_set_modality.TestSetModality"]
    """<p>Specifies whether the test set contains written or spoken data.</p>"""
    status: NotRequired["capo_lex_models_v2.types.test_set_status.TestSetStatus"]
    """<p>The status of the test set.</p>"""
    role_arn: NotRequired["capo_lex_models_v2.types.role_arn.RoleArn"]
    """<p>The Amazon Resource Name (ARN) of an IAM role that has permission to access the test set.</p>"""
    num_turns: NotRequired["capo_lex_models_v2.types.count.Count"]
    """<p>The number of turns in the test set.</p>"""
    storage_location: NotRequired[
        "capo_lex_models_v2.types.test_set_storage_location.TestSetStorageLocation"
    ]
    """<p>Contains information about the location at which the test set is stored.</p>"""
    creation_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>The date and time at which the test set was created.</p>"""
    last_updated_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>The date and time at which the test set was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TestSetSummary:
    out: TestSetSummary = {}  # type: ignore[typeddict-item]
    if data.get("testSetId") is not None:
        out["test_set_id"] = data["testSetId"]
    if data.get("testSetName") is not None:
        out["test_set_name"] = data["testSetName"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("modality") is not None:
        import capo_lex_models_v2.types.test_set_modality

        out["modality"] = capo_lex_models_v2.types.test_set_modality._deserialize_json(
            data["modality"]
        )
    if data.get("status") is not None:
        import capo_lex_models_v2.types.test_set_status

        out["status"] = capo_lex_models_v2.types.test_set_status._deserialize_json(
            data["status"]
        )
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    if data.get("numTurns") is not None:
        out["num_turns"] = data["numTurns"]
    if data.get("storageLocation") is not None:
        import capo_lex_models_v2.types.test_set_storage_location

        out["storage_location"] = (
            capo_lex_models_v2.types.test_set_storage_location._deserialize_json(
                data["storageLocation"]
            )
        )
    if data.get("creationDateTime") is not None:
        import capo_lex_models_v2.types.timestamp

        out["creation_date_time"] = (
            capo_lex_models_v2.types.timestamp._deserialize_json(
                data["creationDateTime"]
            )
        )
    if data.get("lastUpdatedDateTime") is not None:
        import capo_lex_models_v2.types.timestamp

        out["last_updated_date_time"] = (
            capo_lex_models_v2.types.timestamp._deserialize_json(
                data["lastUpdatedDateTime"]
            )
        )
    return out
