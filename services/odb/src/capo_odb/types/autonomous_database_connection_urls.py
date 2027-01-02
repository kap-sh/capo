"""Generated from Smithy shape ``com.amazonaws.odb#AutonomousDatabaseConnectionUrls``."""

from typing_extensions import NotRequired, TypedDict


class AutonomousDatabaseConnectionUrls(TypedDict, closed=True):
    apex_url: NotRequired["str"]
    """<p>The URL for accessing Oracle Application Express (APEX) for the Autonomous Database.</p>"""
    database_transforms_url: NotRequired["str"]
    """<p>The URL for accessing Oracle Database Transforms for the Autonomous Database.</p>"""
    graph_studio_url: NotRequired["str"]
    """<p>The URL for accessing Oracle Graph Studio for the Autonomous Database.</p>"""
    machine_learning_notebook_url: NotRequired["str"]
    """<p>The URL for accessing the Oracle Machine Learning notebook for the Autonomous Database.</p>"""
    machine_learning_user_management_url: NotRequired["str"]
    """<p>The URL for accessing Oracle Machine Learning user management for the Autonomous Database.</p>"""
    mongo_db_url: NotRequired["str"]
    """<p>The URL for accessing the MongoDB API for the Autonomous Database.</p>"""
    ords_url: NotRequired["str"]
    """<p>The URL for accessing Oracle REST Data Services (ORDS) for the Autonomous Database.</p>"""
    spatial_studio_url: NotRequired["str"]
    """<p>The URL for accessing Oracle Spatial Studio for the Autonomous Database.</p>"""
    sql_dev_web_url: NotRequired["str"]
    """<p>The URL for accessing Oracle SQL Developer Web for the Autonomous Database.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AutonomousDatabaseConnectionUrls:
    out: AutonomousDatabaseConnectionUrls = {}  # type: ignore[typeddict-item]
    if data.get("apexUrl") is not None:
        out["apex_url"] = data["apexUrl"]
    if data.get("databaseTransformsUrl") is not None:
        out["database_transforms_url"] = data["databaseTransformsUrl"]
    if data.get("graphStudioUrl") is not None:
        out["graph_studio_url"] = data["graphStudioUrl"]
    if data.get("machineLearningNotebookUrl") is not None:
        out["machine_learning_notebook_url"] = data["machineLearningNotebookUrl"]
    if data.get("machineLearningUserManagementUrl") is not None:
        out["machine_learning_user_management_url"] = data[
            "machineLearningUserManagementUrl"
        ]
    if data.get("mongoDbUrl") is not None:
        out["mongo_db_url"] = data["mongoDbUrl"]
    if data.get("ordsUrl") is not None:
        out["ords_url"] = data["ordsUrl"]
    if data.get("spatialStudioUrl") is not None:
        out["spatial_studio_url"] = data["spatialStudioUrl"]
    if data.get("sqlDevWebUrl") is not None:
        out["sql_dev_web_url"] = data["sqlDevWebUrl"]
    return out
